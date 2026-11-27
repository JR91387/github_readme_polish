<h1 align="center">github-readme-polish</h1>

<p align="center"><em>Turn a sprawling README into a short hub, and move the depth to the wiki.</em></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2F6FEB?style=flat-square" alt="License: MIT"></a>
  <a href="scripts/audit.py"><img src="https://img.shields.io/badge/python-3-2F6FEB?style=flat-square" alt="Python 3"></a>
  <a href="scripts/"><img src="https://img.shields.io/badge/dependencies-none-2F6FEB?style=flat-square" alt="No dependencies"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Claude_Code-skill-2F6FEB?style=flat-square" alt="Claude Code skill"></a>
</p>

A Claude Code skill that audits a GitHub repo's README, root files and wiki against a standard drawn from well-known open-source READMEs, then re-organizes them. Nothing is deleted: long sections move to the wiki and the README links to them.

```text
$ python3 scripts/audit.py ../jobomatic-reusme-skills-database
jobomatic-reusme-skills-database: 12 pass, 4 warn, 10 fail
  FAIL  R1   Hero missing: centered block (README:1)
  FAIL  R3   0 badges (want 4-6)
  FAIL  R7   2 untagged code block(s) at lines [41, 47] (README:41)
  WARN  R13  1 image(s) outside docs/assets/: docs/screenshots/create_resume.png
  FAIL  F    SECURITY.md missing
```

**[Standard](references/STANDARD.md)** · [Skill](SKILL.md) · [README template](references/templates/README_TEMPLATE.md) · [Wiki templates](references/templates/)

## Features

- **Audit:** 13 README rules, required root files and wiki pages, each with a line number.
- **Plan first:** a keep / move / destination table you approve before any edit.
- **Templates:** README, wiki `Home` and wiki `_Sidebar`, ready to fill in.
- **Preview:** renders the README through GitHub's own Markdown engine, in light and dark mode.
- **Safe:** works on a branch, never pushes, and treats wiki pushes (which go live immediately) as a separate step.

## Quick start

```bash
git clone https://github.com/JR91387/github_readme_polish ~/.claude/skills/github-readme-polish
```

Then, in Claude Code inside any repo:

```text
/github-readme-polish
```

Or run the audit on its own:

```bash
python3 ~/.claude/skills/github-readme-polish/scripts/audit.py /path/to/repo
```

## How it works

1. **Audit:** `scripts/audit.py` scores the README, root files and wiki.
2. **Plan:** Claude maps every README section and wiki page to keep, move or merge, and asks before editing.
3. **Apply:** README rewritten from the template on a branch, images moved to `docs/assets/`, wiki pages created.
4. **Verify:** re-audit, then light and dark screenshots via `scripts/render.py` and headless Chrome.
5. **Ship:** you open the pull request; the wiki is pushed after it merges.

## The standard

| Area | Rule |
|---|---|
| Hero | Centered logo with a dark-mode version, a one-line tagline, 4–6 flat-square badges in one color |
| Demo | Screenshot, GIF or before/after code within the first screen |
| Install | 3 commands or fewer, with language-tagged code blocks |
| Length | 80–150 lines; depth lives in the wiki |
| Root files | LICENSE, PRIVACY, SECURITY, CONTRIBUTING, CHANGELOG, AGENTS.md, `docs/assets/` |

Full rules, with the projects each one came from: [references/STANDARD.md](references/STANDARD.md).

## Your data

`audit.py` runs locally. It only goes online to `git clone` the repo's public wiki. `render.py` sends the README text to GitHub's public `/markdown` API, so use it only on text that is going to GitHub anyway.

## Contributing

Issues and pull requests are welcome. Run `ruff check scripts/` before you open a pull request.

## License

MIT. See [LICENSE](LICENSE).

---

<sub>Made by Jerry Reinitz, software engineer · <a href="https://github.com/JR91387">github.com/JR91387</a> · <a href="https://jerryreinitz.com">jerryreinitz.com</a></sub>
