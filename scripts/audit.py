#!/usr/bin/env python3
"""Audit a repo's README, root files and GitHub wiki against the github-readme-polish standard.

Usage: audit.py <repo_dir> [--wiki <wiki_dir_or_git_url>] [--json]
Exit: 0 = no FAIL, 1 = at least one FAIL, 2 = usage error.
Standard library only.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REQUIRED_ROOT = ["README.md", "LICENSE", "PRIVACY.md", "SECURITY.md",
                 "CONTRIBUTING.md", "CHANGELOG.md", "AGENTS.md"]
RECOMMENDED_ROOT = [".editorconfig"]
REQUIRED_DIRS = [".github", "docs/assets"]
WIKI_PAGES = ["Home", "Install", "Guide", "FAQ", "_Sidebar"]
BADGE_RE = re.compile(r"shields\.io|badge\.svg|badgen\.net|/badge/")
IMG_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)[^)]*\)|<img\b([^>]*)>', re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
QUICKSTART_RE = re.compile(r"quick ?start|install|get(ting)? started|setup", re.IGNORECASE)


def attr(tag, name):
    m = re.search(rf'{name}\s*=\s*"([^"]*)"', tag, re.IGNORECASE)
    return m.group(1) if m else None


def strip_fences(lines):
    """Yield (lineno, line, in_fence) so headings inside code blocks are ignored."""
    fence = None
    for i, line in enumerate(lines, 1):
        m = re.match(r"^\s*(```+|~~~+)", line)
        if m:
            fence = None if fence and m.group(1)[0] == fence[0] else (fence or m.group(1))
            yield i, line, True
            continue
        yield i, line, fence is not None


def code_blocks(lines):
    """Return [(start_line, lang, body_lines)]."""
    out, cur = [], None
    for i, line in enumerate(lines, 1):
        m = re.match(r"^\s*(```+|~~~+)\s*([\w+#.-]*)", line)
        if m and cur is None:
            cur = [i, m.group(2), []]
        elif m and cur is not None:
            out.append(tuple(cur))
            cur = None
        elif cur is not None:
            cur[2].append(line)
    return out


def images(text):
    out = []
    for m in IMG_RE.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        if m.group(2) is not None:
            out.append({"line": line, "src": m.group(2), "alt": m.group(1)})
        else:
            tag = m.group(3)
            out.append({"line": line, "src": attr(tag, "src") or "", "alt": attr(tag, "alt")})
    return out


def badge_color(src):
    """Color of a shields.io badge: ?color= param, else the last dash field of /badge/label-msg-color."""
    m = re.search(r"[?&]color=([0-9A-Za-z]+)", src)
    if m:
        return m.group(1).lower()
    m = re.search(r"/badge/([^?]+)", src)
    if m:
        last = m.group(1).replace("--", "\0").split("-")[-1].removesuffix(".svg")
        return last.lower() if re.fullmatch(r"[0-9a-fA-F]{6}|[a-z]+", last) else None
    return None


def luminance(color):
    """Relative luminance 0..1 of a 6-digit hex color, None for named colors."""
    if not re.fullmatch(r"[0-9a-f]{6}", color):
        return None
    ch = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    ch = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def norm(src):
    return src.removeprefix("./")


def is_local(src):
    return not re.match(r"^(https?:)?//|^data:", src)


def tracked_files(repo):
    try:
        r = subprocess.run(["git", "-C", str(repo), "ls-files"], capture_output=True, text=True, check=True)
        return set(r.stdout.splitlines())
    except (subprocess.CalledProcessError, FileNotFoundError):
        return {str(p.relative_to(repo)) for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}


def audit_readme(repo, files):
    res = []

    def add(rule, status, msg, line=None):
        res.append({"rule": rule, "status": status, "msg": msg, "line": line})

    readme = next((repo / n for n in ("README.md", "readme.md", "Readme.md") if (repo / n).exists()), None)
    if not readme:
        add("R0", "FAIL", "No README.md at repo root")
        return res
    text = readme.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    heads = [(i, len(HEADING_RE.match(l).group(1)), HEADING_RE.match(l).group(2).strip())
             for i, l, f in strip_fences(lines) if not f and HEADING_RE.match(l)]
    h2 = [h for h in heads if h[1] == 2]
    first_h2 = h2[0][0] if h2 else len(lines) + 1
    hero = "\n".join(lines[:first_h2 - 1])
    imgs = images(text)
    badges = [im for im in imgs if BADGE_RE.search(im["src"])]
    media = [im for im in imgs if not BADGE_RE.search(im["src"])]

    # R1 centered hero with title + tagline
    has_center = 'align="center"' in hero
    has_title = bool(re.search(r"<h1|^# ", hero, re.MULTILINE)) or any(
        m["line"] < first_h2 and not BADGE_RE.search(m["src"]) for m in imgs)
    has_tagline = bool(re.search(r"<em>|^\*[^*].*\*$|^_[^_].*_$", hero, re.MULTILINE))
    missing = [n for n, ok in (("centered block", has_center), ("title", has_title), ("tagline", has_tagline)) if not ok]
    add("R1", "PASS" if not missing else ("FAIL" if not has_center else "WARN"),
        "Hero has centered block, title and tagline" if not missing else "Hero missing: " + ", ".join(missing), 1)

    # R2 dark-mode logo
    ok = "<picture" in hero and "prefers-color-scheme: dark" in hero
    add("R2", "PASS" if ok else "WARN", "Logo has dark-mode <picture>" if ok else "No <picture> with a dark-mode logo in the hero")

    # R3 badges
    styles = {re.search(r"style=([\w-]+)", b["src"]).group(1) if "style=" in b["src"] else "default" for b in badges}
    colors = {c for c in (badge_color(b["src"]) for b in badges) if c}
    msgs = []
    if not 4 <= len(badges) <= 6:
        msgs.append(f"{len(badges)} badges (want 4-6)")
    if badges and styles != {"flat-square"}:
        msgs.append("styles " + ",".join(sorted(styles)) + " (want flat-square only)")
    if len(colors) > 1:
        msgs.append("colors " + ",".join(sorted(colors)) + " (want one)")
    extreme = sorted(c for c in colors if (lum := luminance(c)) is not None and not 0.04 <= lum <= 0.85)
    if extreme:
        msgs.append("color " + ",".join(extreme) + " vanishes in light or dark mode (try 2f6feb)")
    add("R3", "PASS" if not msgs else ("FAIL" if not badges else "WARN"),
        f"{len(badges)} flat-square badges, one color" if not msgs else "; ".join(msgs),
        badges[0]["line"] if badges else None)

    # R4 show it working before the 2nd H2 (or within 40 lines)
    limit = h2[1][0] if len(h2) > 1 else min(40, len(lines))
    early_media = [m for m in media if m["line"] <= limit and "logo" not in m["src"].lower()]
    early_code = [c for c in code_blocks(lines) if c[0] <= limit]
    ok = bool(early_media or early_code)
    add("R4", "PASS" if ok else "FAIL",
        "Demo (screenshot/GIF/code) appears early" if ok else f"No screenshot, GIF or code before line {limit}")

    # R6 quick start <=3 commands
    qs = next((h for h in heads if h[1] >= 2 and QUICKSTART_RE.search(h[2])), None)
    if not qs:
        add("R6", "FAIL", "No Quick start / Install section")
    else:
        blocks = [c for c in code_blocks(lines) if c[0] > qs[0]]
        if not blocks:
            add("R6", "WARN", f"'{qs[2]}' has no code block", qs[0])
        else:
            cmds = [l for l in blocks[0][2] if l.strip() and not l.strip().startswith("#")]
            add("R6", "PASS" if len(cmds) <= 3 else "WARN",
                f"First install block has {len(cmds)} command(s)" + ("" if len(cmds) <= 3 else " (want <=3)"), blocks[0][0])

    # R7 language tags
    untagged = [c[0] for c in code_blocks(lines) if not c[1]]
    add("R7", "PASS" if not untagged else "FAIL",
        "Every code block has a language tag" if not untagged else f"{len(untagged)} untagged code block(s) at lines {untagged[:8]}",
        untagged[0] if untagged else None)

    # R8 length
    n = len(lines)
    add("R8", "PASS" if 80 <= n <= 150 else "WARN", f"{n} lines" + ("" if 80 <= n <= 150 else " (want 80-150)"))

    # R9 dot-separated wiki link line near the top
    top = lines[:max(first_h2 + 15, 50)]
    navline = next((i for i, l in enumerate(top, 1) if "·" in l and "/wiki" in l), None)
    add("R9", "PASS" if navline else "WARN",
        "Wiki link line found" if navline else "No `Install · Guide · FAQ` style link line into the wiki near the top", navline)

    # R10 headings
    emoji_h2 = [h for h in h2 if EMOJI_RE.search(h[2])]
    msgs = []
    if not 6 <= len(h2) <= 12:
        msgs.append(f"{len(h2)} H2 sections (want 6-12)")
    if emoji_h2 and len(emoji_h2) != len(h2):
        msgs.append(f"emoji on {len(emoji_h2)} of {len(h2)} H2s (all or none)")
    add("R10", "PASS" if not msgs else "WARN", f"{len(h2)} H2 sections, consistent" if not msgs else "; ".join(msgs))

    # R11 alt text
    noalt = [m["line"] for m in media if not (m["alt"] or "").strip()]
    add("R11", "PASS" if not noalt else "FAIL",
        "Every image has alt text" if not noalt else f"{len(noalt)} image(s) without alt text at lines {noalt[:8]}",
        noalt[0] if noalt else None)

    # R13 image location + existence
    local = [m for m in media if is_local(m["src"])]
    wrong = [m for m in local if not norm(m["src"]).startswith("docs/assets/")]
    missing = [m for m in local if norm(m["src"]).split("#")[0] not in files]
    msgs = []
    if wrong:
        msgs.append(f"{len(wrong)} image(s) outside docs/assets/: " + ", ".join(sorted({m['src'] for m in wrong})[:4]))
    if missing:
        msgs.append(f"{len(missing)} image path(s) not in the repo: " + ", ".join(sorted({m['src'] for m in missing})[:4]))
    remote_self = [m for m in media if "raw.githubusercontent.com" in m["src"] or "/blob/" in m["src"]]
    if remote_self:
        msgs.append(f"{len(remote_self)} image(s) use absolute GitHub URLs; use relative docs/assets/ paths")
    add("R13", "PASS" if not msgs else ("FAIL" if missing else "WARN"),
        "All images are relative paths under docs/assets/" if not msgs else "; ".join(msgs))

    add("R12", "INFO", "Catalog index table (Name | Guide | Live preview): check by hand if this repo is a catalog")
    return res


def audit_root(repo, files):
    res = []
    for f in REQUIRED_ROOT:
        ok = (repo / f).exists() or any(x.split("/")[0].upper().startswith(f.split(".")[0]) for x in files if "/" not in x)
        res.append({"rule": "F", "status": "PASS" if ok else "FAIL", "msg": f + (" present" if ok else " missing"), "line": None})
    for f in RECOMMENDED_ROOT:
        ok = (repo / f).exists()
        res.append({"rule": "F", "status": "PASS" if ok else "WARN", "msg": f + (" present" if ok else " missing (recommended)"), "line": None})
    for d in REQUIRED_DIRS:
        ok = (repo / d).is_dir() or any(x.startswith(d + "/") for x in files)
        res.append({"rule": "F", "status": "PASS" if ok else "FAIL", "msg": d + "/" + (" present" if ok else " missing"), "line": None})
    return res


def wiki_url_from_origin(repo):
    try:
        url = subprocess.run(["git", "-C", str(repo), "remote", "get-url", "origin"],
                             capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    m = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(\.git)?$", url)
    return f"https://github.com/{m.group(1)}/{m.group(2)}.wiki.git" if m else None


def audit_wiki(spec):
    res = []
    if not spec:
        return [{"rule": "W", "status": "WARN", "msg": "No wiki checked (no GitHub origin; pass --wiki)", "line": None}]
    path = Path(spec)
    tmp = None
    if not path.is_dir():
        tmp = tempfile.TemporaryDirectory()
        path = Path(tmp.name) / "wiki"
        r = subprocess.run(["git", "clone", "-q", "--depth", "1", spec, str(path)],
                           check=False, capture_output=True, text=True, env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin"})
        if r.returncode != 0:
            return [{"rule": "W", "status": "FAIL", "msg": f"Wiki has no pages or is unreachable: {spec}", "line": None}]
    pages = {p.stem for p in path.glob("*.md")}
    for p in WIKI_PAGES:
        ok = p in pages
        res.append({"rule": "W", "status": "PASS" if ok else "FAIL", "msg": f"wiki {p}.md" + (" present" if ok else " missing"), "line": None})
    extra = sorted(pages - set(WIKI_PAGES))
    if extra:
        res.append({"rule": "W", "status": "INFO", "msg": f"{len(extra)} other wiki page(s): " + ", ".join(extra[:10]), "line": None})
    if tmp:
        tmp.cleanup()
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("repo")
    ap.add_argument("--wiki", help="local wiki checkout or .wiki.git URL (default: derived from origin)")
    ap.add_argument("--no-wiki", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    if not repo.is_dir():
        print(f"not a directory: {repo}", file=sys.stderr)
        return 2
    files = tracked_files(repo)
    results = audit_readme(repo, files) + audit_root(repo, files)
    if not a.no_wiki:
        results += audit_wiki(a.wiki or wiki_url_from_origin(repo))
    counts = {s: sum(r["status"] == s for r in results) for s in ("PASS", "WARN", "FAIL", "INFO")}
    if a.json:
        print(json.dumps({"repo": str(repo), "counts": counts, "results": results}, indent=2))
    else:
        print(f"{repo.name}: {counts['PASS']} pass, {counts['WARN']} warn, {counts['FAIL']} fail")
        for r in results:
            loc = f" (README:{r['line']})" if r["line"] else ""
            print(f"  {r['status']:4}  {r['rule']:3}  {r['msg']}{loc}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
