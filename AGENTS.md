# AGENTS.md

Instructions for AI coding agents working on this repo.

- **Layout:** `SKILL.md` is the skill entry point. `scripts/` holds the tools, standard library only. `references/` holds the standard and templates.
- **Rule IDs:** R1–R13, F (root files) and W (wiki) must match between `references/STANDARD.md` and `scripts/audit.py`.
- **Checks:** run `ruff check scripts/`. Then run `audit.py` on at least two real repos and read the output; a rule change must not flip results you can't explain.
- **Safety:** never add network calls beyond the wiki `git clone` and the opt-in `render.py` API call. Never make the skill push, open PRs or edit wikis without the user's explicit go.
