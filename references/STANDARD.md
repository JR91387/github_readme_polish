# README standard

Applies to every repo this skill polishes. Template: `templates/README_TEMPLATE.md`.
Wiki starters: `templates/WIKI_Home_TEMPLATE.md`, `templates/WIKI_Sidebar_TEMPLATE.md`.

## Rules

| # | Rule | Seen in |
|---|---|---|
| 1 | Centered hero: logo, name, one-line tagline, badge row. | Ponytail, Wagtail, Prettier, Paperless |
| 2 | Logo uses `<picture>` with a dark-mode version. | Ponytail, Wagtail, Paperless |
| 3 | 4–6 badges, `style=flat-square`, one color for all (default `2F6FEB`; never near-black or near-white, which vanish in one theme). Each links somewhere useful. | Ponytail, Prettier |
| 4 | Show it working within the first 20 lines: screenshot, GIF, or before/after code. | n8n, Wagtail, Prettier, STIG Manager |
| 5 | Terminal demos are recorded GIFs in `docs/assets/`. | Wagtail |
| 6 | Install in 3 commands or fewer, copy-paste ready. | All |
| 7 | Every code block has a language tag (`bash`, `js`, `sql`…). The tag turns on color. | Prettier, all |
| 8 | Short hub: 80–150 lines. Depth goes in the GitHub wiki. | n8n, Paperless, Prettier, Wagtail |
| 9 | One dot-separated link line into the wiki near the top: `Install · Guide · FAQ`. | Prettier |
| 10 | Headings are plain nouns, 8–12 sections, in the template order. No mixed emoji. | All |
| 11 | Screenshots get a `###` caption heading or alt text that says what is shown. | STIG Manager |
| 12 | Catalog repos: index table `Name \| Guide \| Live preview`, one row per item. | website_designs |
| 13 | Images live in `docs/assets/` only. Versioned names (`_v1`, `_v2`). | Paperless, STIG Manager, Caveman |

## Section order

1. Hero (logo, name, tagline, badges, demo)
2. Description (two sentences) and the wiki link line
3. Features
4. Quick start
5. How it works (diagram)
6. Your data (privacy summary)
7. Contributing
8. License

## Root files

| File | Required |
|---|---|
| `README.md` | Yes |
| `LICENSE` | Yes |
| `PRIVACY.md` | Yes |
| `SECURITY.md` | Yes |
| `CONTRIBUTING.md` | Yes |
| `CHANGELOG.md` | Yes |
| `AGENTS.md` | Yes (instructions for AI coding agents) |
| `.editorconfig` | Recommended |
| `.github/` | Yes (CI workflows, issue and PR templates) |
| `docs/assets/` | Yes (all README and wiki images) |

## Wiki

- Every repo wiki has `Home`, `Install`, `Guide`, `FAQ` and a `_Sidebar`.
- The README links into the wiki; the wiki links back to the README.
- Wiki images reference `docs/assets/` in the main repo (raw URLs), so there is one copy.
