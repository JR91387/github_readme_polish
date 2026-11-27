# Contributing

Issues and pull requests are welcome.

## Before you open a pull request

```bash
ruff check scripts/
python3 -I scripts/audit.py /path/to/any/repo --no-wiki
```

- **Scripts:** use only the Python standard library.
- **Rules:** a rule change updates three places together: `references/STANDARD.md`, the check in `scripts/audit.py` (same rule ID), and the templates if they are affected.
- **Evidence:** a new rule names at least one well-known repo that follows it.
- **Changelog:** add a line to `CHANGELOG.md`.
