# Privacy

github-readme-polish collects nothing and sends nothing to its author.

| Part | What goes online |
|---|---|
| `scripts/audit.py` | Runs on your computer. It reads your local checkout. If the repo has a GitHub remote, it runs `git clone` on that repo's public wiki. |
| `scripts/render.py` | Sends the Markdown file you give it to GitHub's public `/markdown` API, and loads GitHub's stylesheet from cdn.jsdelivr.net when you open the preview. Use it only on text that is going to GitHub anyway. |
| `SKILL.md` | Instructions for Claude Code. Whatever Claude Code reads while following them goes to the model provider you use with Claude Code, under that provider's terms. |

No telemetry, analytics, accounts or tokens.
