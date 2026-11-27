# AGENTS.md

Canonical instructions for every coding agent working in `0thernes/unsolved-black-hole-problems`
(Codex, Claude Code, Gemini CLI, Antigravity, Cursor, Grok, and others).
`CLAUDE.md`, `GEMINI.md`, `.cursor/rules/build-standard.mdc`, and `llms.txt` only point here.
Edit this file, never the pointer files.

## Project

- Name: `unsolved-black-hole-problems` (archived as `0TH-DISC-006`)
- Purpose: Ranked, schema-validated research catalogue and RAG corpus of 16 open problems in black-hole physics (`problems/01-*` through `problems/16-*`). Catalogues open problems only — **solves 0/16 problems** (and contributes **0/1,900** solutions to the companion `unsolved-problems-mega-atlas`).
- Author: Alexander Stephen Donahue (`0thernes`, ORCID `0009-0006-8168-9648`, `0_0@0thernes.art`, Independent Researcher, Spokane, WA, USA). Never assert `"0thernes LLC"` in any file.
- Manifest: `repo.yaml` (Build Standard for LLMs v1.2.0)
- Single version source: `VERSION` (`0.1.0`, kept consistent with `CITATION.cff` and `CHANGELOG.md`)
- Stack: Python 3.12+ (stdlib + optional `jsonschema` for Draft 2020-12 schema validation), JSON, Markdown, JSONL
- License: Proprietary — All Rights Reserved (source-viewing with scholarly citation/review welcomed; see `LICENSE`; do not alter the copyright holder in `LICENSE` without owner instruction)
- Status: active (catalogue maintained; open for expert review)

## Layout

- `problems/<NN-slug>/problem.json`: Canonical structured source-of-truth per problem (16 entries, ranks 1..16)
- `problems/<NN-slug>/README.md`: Narrative summary per problem
- `schema/problem.schema.json`, `schema/ERD.md`: Draft 2020-12 JSON Schema and entity-relationship docs
- `scripts/validate.py`: Structural, schema, rank-contiguity, README-link, and citation-presence validator
- `scripts/build_rag.py`: Deterministic generator for `rag/INDEX.jsonl` (584 records: 16 problem, 407 paper, 161 physicist)
- `scripts/render_readme.py`, `scripts/apply_enrichment.py`: Problem README renderer and enrichment merger
- `rag/INDEX.jsonl`: Generated retrieval corpus (never hand-edit; rebuild with `scripts/build_rag.py`)
- `tests/test_catalogue.py`: Automated unittest suite (positive + negative tests)
- `docs/`: `AI_REVIEW.md`, `ACADEMIC_REVIEW_REQUEST.md`, `audits/`, `logs/`

## Commands

Run from the repository root (also wrapped in `justfile`):

- Validate schema, structure, and citation presence: `python scripts/validate.py`
- Rebuild deterministic RAG corpus and check for drift: `python scripts/build_rag.py && git diff --exit-code -- rag/INDEX.jsonl`
- Run automated unit tests: `python -m unittest discover -s tests -p "test_*.py" -v`

## Hard rules (Build Standard v1.2.0)

- R1. Nothing may gate, block, or slow a commit or push. No branch protection, no required status checks, no commit/tag signing requirements, no git hooks, no push protection, no merge queues, and no blocking SAST/coverage gates.
- R2. Commit and push straight to `main`. No pull requests and no feature branches. Fixes for failing checks are follow-up commits to `main`.
- R3. CI is informational. A red CI run is a finding to fix, never a barrier.
- R4. Banned tools and files: no `.github/dependabot.yml`, no Renovate config, no PR templates, no `.coderabbit.yaml`, no Copilot review or `.github/copilot-instructions.md`, no `FUNDING.yml` unless the owner asks.
- R5. One-person lean, not corporate. Prefer one file over a framework and one command over a checklist.
- R6. Never fabricate. Never claim any open problem is solved (0/16 here; 0/1,900 in the companion mega-atlas). Never invent DOIs, arXiv IDs, or claim the mechanical citation-presence check proves bibliographic accuracy.
- R7. Classify every finding as exactly one of: `bug`, `error`, `issue`, `problem`, `concern`, `dilemma`, `conflict`, `gap`, `hole`, `blindspot`.
- R8. Precedence when rules collide: owner's explicit instruction, then R1–R8, then Build Standard v1.2.0 items, then ecosystem conventions.

## Finding classes

- `bug`: Defect in program logic (code runs but diverges from spec/intent).
- `error`: Wrong artifact or failed execution outside program logic (wrong number, claim, doc, config, version, build, or command).
- `issue`: Weakness in something that exists (works and not wrong, but unclear, inconsistent, fragile, or hard to maintain).
- `problem`: External obstacle blocking progress not caused by this project's own code/artifacts.
- `concern`: Risk that has not caused harm yet (future failure, misleading wording, cost, security/legal exposure).
- `dilemma`: Trade-off between valid options depending on owner priorities.
- `conflict`: Two requirements, sources, or rules contradict each other.
- `gap`: Something required or expected is missing, while nothing present is wrong.
- `hole`: Missing check or safeguard that could let a defect slip through unnoticed.
- `blindspot`: Unexamined user, platform, failure mode, or assumption.

## Known traps

- **`rag/INDEX.jsonl` drift gate:** CI rebuilds `rag/INDEX.jsonl` via `scripts/build_rag.py` and checks `git diff --quiet -- rag/INDEX.jsonl`. Whenever any `problems/*/problem.json` changes, re-run `python scripts/build_rag.py` and commit the updated index.
- **README problem links:** `scripts/validate.py` verifies that `README.md` contains `problems/<NN-slug>/` for every on-disk problem folder (ranks 1..16 contiguous).
- **Citation presence vs verification:** `scripts/validate.py` checks only that every paper has a non-empty `identifier` or `note`. Never describe that check as confirming bibliographic accuracy or proving absence of citation errors (see 2026-11-26 audit in `CHANGELOG.md`).
- **Windows bracketed path (`[Vibe Coded (AI)]`):** Always use `-LiteralPath` in PowerShell file cmdlets.
