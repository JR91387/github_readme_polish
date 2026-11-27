#!/usr/bin/env python3
"""Render a Markdown file the way GitHub does, into a local HTML preview.

Usage: render.py <file.md> <out.html> [--repo OWNER/REPO] [--dark]
Sends the Markdown text to GitHub's public /markdown API (GFM mode), so only
use it on content that is going to GitHub anyway. Relative image paths are
rewritten to file:// paths next to the source file so the preview shows them.
Standard library only. Unauthenticated limit: 60 calls/hour.
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

CSS = "https://cdn.jsdelivr.net/npm/github-markdown-css@5.8.1/github-markdown-{mode}.min.css"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--repo", help="OWNER/REPO, so issue and #anchor links resolve")
    ap.add_argument("--dark", action="store_true", help="render with GitHub's dark theme")
    a = ap.parse_args()
    src = Path(a.src).resolve()
    body = {"text": src.read_text(encoding="utf-8"), "mode": "gfm"}
    if a.repo:
        body["context"] = a.repo
    req = urllib.request.Request("https://api.github.com/markdown", data=json.dumps(body).encode(),
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "github-readme-polish"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode()
    except urllib.error.HTTPError as e:
        print(f"GitHub /markdown API error {e.code}: {e.read().decode()[:200]}", file=sys.stderr)
        return 1
    base = src.parent.as_uri() + "/"
    html = re.sub(r'(src|srcset)="(?!https?:|data:|/|#)([^"]+)"', lambda m: f'{m.group(1)}="{base}{m.group(2)}"', html)
    mode = "dark" if a.dark else "light"
    bg = "#0d1117" if a.dark else "#ffffff"
    Path(a.out).write_text(
        f'<!doctype html><meta charset="utf-8"><title>{src.name} preview</title>'
        f'<link rel="stylesheet" href="{CSS.format(mode=mode)}">'
        f'<style>body{{background:{bg};margin:0}}.markdown-body{{max-width:1012px;margin:0 auto;padding:32px}}</style>'
        f'<article class="markdown-body">{html}</article>', encoding="utf-8")
    print(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
