# Configuration

Runtime flags and environment notes for `unsolved-black-hole-problems`
(Build Standard A33).

## Environment variables

This repository uses no secret keys, network credentials, or `.env` files.
All scripts in `scripts/` use Python 3.12+ standard library (`jsonschema` is
optional locally and installed in GitHub Actions CI for full Draft 2020-12
schema validation).

## Script options

- `python scripts/validate.py`: no arguments; validates all `problems/*/problem.json`
  files against `schema/problem.schema.json`, checks contiguous ranks `1..N`,
  README links, and citation identifier/note presence.
- `python scripts/build_rag.py`: no arguments; deterministically regenerates
  `rag/INDEX.jsonl` from `problems/*/problem.json`.
- `python scripts/render_readme.py [--force]`: renders `problems/*/README.md`
  from `problem.json` (`--force` overwrites existing files).
- `python -m unittest discover -s tests -p "test_*.py" -v`: runs positive and
  negative automated catalogue tests.
