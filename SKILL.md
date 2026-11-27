---
name: github-readme-polish
description: Audit and re-organize a GitHub repo's README and wiki to a proven standard (centered hero, dark-mode logo, one-style badges, early demo, 3-command quick start, short hub README with depth moved to the wiki, standard root files). Use when asked to "polish the README", "clean up the README/wiki", "re-org the docs to our standard", "audit the README", or /github-readme-polish.
---

# GitHub README Polish

Re-organizes a repo's README and wiki to the standard in `references/STANDARD.md`.
Content is **moved, never dropped**: the README becomes a short hub and the depth goes to the wiki.

Paths below are relative to this skill folder (`SKILL_DIR`). `REPO` is the target repo checkout.

## 1. Audit

```bash
python3 -I "$SKILL_DIR/scripts/audit.py" "$REPO"            # README + root files + wiki (wiki URL from origin)
python3 -I "$SKILL_DIR/scripts/audit.py" "$REPO" --json     # same, machine-readable
python3 -I "$SKILL_DIR/scripts/audit.py" "$REPO" --no-wiki  # skip the wiki clone
```

Exit 1 means at least one FAIL. Rule IDs (R1–R13, F, W) match `references/STANDARD.md`.

## 2. Inventory and plan

Read the README and every wiki page. Build one table and show it to the user before editing anything:

| Current section / page | Action | Destination |
|---|---|---|
| e.g. "Installing on Windows" (60 lines) | Move | wiki `Install` |
| e.g. "Features" | Keep, trim to bullets | README |

- **Stays in the README:** hero, two-sentence description, wiki link line, Features, Quick start, How it works, Your data, Contributing, License (`references/templates/README_TEMPLATE.md` order).
- **Goes to the wiki:** per-platform install, configuration, long usage guides, FAQ, architecture, development and release notes.
- Existing wiki pages keep their names. Merging or renaming a page needs the user's OK. Leave a one-line stub page that links to the new location, because GitHub wikis have no redirects.
- List every root file the standard needs (F rows) that is missing. PRIVACY, SECURITY and CONTRIBUTING need the owner's facts, so ask for those rather than inventing policy.
- Get approval for the plan before step 3.

## 3. Apply

1. Work on a branch: `git -C "$REPO" switch -c docs/readme-polish`.
2. Move images into `docs/assets/` with `git mv` and update every reference in the README and wiki.
3. Rewrite the README from `references/templates/README_TEMPLATE.md`. Use only badges that point at something real: no CI badge without CI, no release badge without releases.
4. Wiki: `git clone https://github.com/OWNER/REPO.wiki.git` into a scratch folder, then add `Home`, `Install`, `Guide`, `FAQ` and `_Sidebar` from `references/templates/WIKI_*`. Wiki images use raw URLs into the main repo's `docs/assets/`.
5. Keep, untouched: license text, author or attribution credit lines, and anything legal.

## 4. Verify

```bash
python3 -I "$SKILL_DIR/scripts/audit.py" "$REPO"
python3 -I "$SKILL_DIR/scripts/render.py" "$REPO/README.md" /tmp/readme_light.html --repo OWNER/REPO
python3 -I "$SKILL_DIR/scripts/render.py" "$REPO/README.md" /tmp/readme_dark.html --repo OWNER/REPO --dark
google-chrome --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=8000 --window-size=1100,1800 --screenshot=/tmp/readme_light.png file:///tmp/readme_light.html
google-chrome --headless=new --disable-gpu --force-dark-mode --hide-scrollbars --virtual-time-budget=8000 --window-size=1100,1800 --screenshot=/tmp/readme_dark.png file:///tmp/readme_dark.html
```

Look at both screenshots. Check that the hero is centered, the dark logo swaps in, badges are on one line in one color, and there are no broken images.
`render.py` sends the Markdown to GitHub's public `/markdown` API (60 calls an hour without a token), so only run it on text that is going to GitHub anyway.

## 5. Ship

- README and root-file changes go through a pull request. Pushes and PRs need the user's explicit go.
- **Wiki pushes go live immediately**: there is no PR review for a wiki. Push the wiki only after the README PR merges and the user says go.
- On a repo you don't own, prepare the branch and the wiki pages, and let the owner submit them.

## Gotchas

- `--sparse` clones still list every file in `git ls-files`, so the image-exists check works without a full checkout.
- A README that opens with an announcement H2 (e.g. "New: …") before the logo fails R1. That is by design: the hero comes first.
- `<picture>` dark swaps only show in a browser in dark mode, so use `--force-dark-mode` for the screenshot. The GitHub CSS theme alone does not trigger the swap.
- Without `--virtual-time-budget`, Chrome can take the screenshot before remote badge images load.
- Some projects use `###` for every section. R10 then reports 0 H2s. Promote them to `##`.

<!-- github-readme-polish by Jerry Reinitz, software engineer · https://jerryreinitz.com · https://github.com/JR91387 -->
