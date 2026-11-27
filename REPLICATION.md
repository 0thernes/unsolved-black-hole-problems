# Replication protocol

How to reproduce the schema validation, deterministic RAG corpus build, and automated unit tests
of `unsolved-black-hole-problems` from a clean clone. (Build Standard v1.2.0: B01, B43, B44.)

## Requirements

- **Python:** Python 3.12+ (stdlib runs all structural checks and unit tests; install `jsonschema`
  to enable full Draft 2020-12 JSON Schema validation matching CI).
- **OS:** Linux, Windows, or macOS.
- **Network:** Not required after cloning (except installing `jsonschema` via `pip` if absent).

## Steps

```bash
git clone https://github.com/0thernes/unsolved-black-hole-problems.git
cd unsolved-black-hole-problems

# Optional (matches CI full schema check):
pip install jsonschema

# 1. Validate directory layout, problem.json schema, rank contiguity, README links, and citation presence
python scripts/validate.py

# 2. Rebuild the RAG index deterministically and confirm zero drift against git
python scripts/build_rag.py
git diff --exit-code -- rag/INDEX.jsonl

# 3. Run the automated unit test suite (positive + negative tests)
python -m unittest discover -s tests -p "test_*.py" -v
```

## Expected results

| Check | Expected output | Tolerance |
|---|---|---|
| `python scripts/validate.py` | `Catalogue validation passed.` (exit 0) | Exact |
| `python scripts/build_rag.py` | `Wrote 584 RAG records to rag/INDEX.jsonl` (16 problem, 407 paper, 161 physicist) | Exact |
| `git diff --exit-code -- rag/INDEX.jsonl` | Empty diff (exit 0) | Byte-identical |
| `python -m unittest discover -s tests -p "test_*.py" -v` | All tests pass (`OK`, 0 failures, 0 errors) | Exact |

## Reporting

Open an issue on `https://github.com/0thernes/unsolved-black-hole-problems/issues` with your
Python version, OS, commit SHA, command run, and observed output. For scientific or bibliographic
corrections, use the academic review issue template.

## Replication log

| Date | Who | Machine and OS | Version / Commit | Outcome | Notes |
|---|---|---|---|---|---|
| 2026-11-26 | GitHub Actions CI | `ubuntu-latest`, Python 3.12 + `jsonschema` | `9604bc4` | PASS | Run `45912603950`: `validate.py` passed, `rag/INDEX.jsonl` zero drift |
| 2026-11-27 | Local verification (author workstation) | Windows 11, Python 3.12 | `0.1.0` (hardening commit) | PASS | `validate.py` passed, `build_rag.py` wrote 584 records with 0 diff, `tests/test_catalogue.py` passed |
