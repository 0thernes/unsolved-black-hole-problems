# unsolved-black-hole-problems task runner (Build Standard A31, B01)
set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

default: validate test

# Validate all 16 problem.json entries, README links, and citation-presence rules
validate:
    python scripts/validate.py

# Rebuild deterministic rag/INDEX.jsonl and confirm zero drift
build-rag:
    python scripts/build_rag.py
    git diff --exit-code -- rag/INDEX.jsonl

# Run automated unit tests (positive + negative checks)
test:
    python -m unittest discover -s tests -p "test_*.py" -v

# Clean-clone reproduction of all validation, RAG determinism, and tests
reproduce:
    python scripts/validate.py
    python scripts/build_rag.py
    git diff --exit-code -- rag/INDEX.jsonl
    python -m unittest discover -s tests -p "test_*.py" -v
