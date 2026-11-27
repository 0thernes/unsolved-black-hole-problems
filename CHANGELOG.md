# Changelog

## [0.1.0] - 2026-11-27 — Build Standard v1.2.0 hardening and automated tests

Repository hygiene, Build Standard v1.2.0 alignment, and automated unit tests.
No problem data or RAG records changed (0/16 open problems solved).

- Added single version source `VERSION` (`0.1.0`, synchronized with
  `CITATION.cff` and this changelog), `SECURITY.md`, `CLAIMS.md`,
  `LIMITATIONS.md`, `REPLICATION.md`, `repo.yaml`, `justfile`, and canonical
  agent entry points (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`,
  `.cursor/rules/build-standard.mdc`, `llms.txt`).
- Added `tests/test_catalogue.py` (`unittest`) verifying catalogue validation,
  exact RAG record breakdown (`584` records = `16` problem + `407` paper +
  `161` physicist), zero-solved invariant (`0/16`), deterministic RAG rebuild,
  and negative schema/citation-integrity tests; wired into `.github/workflows/ci.yml`.
- Added `Quickstart` and `Usage` sections to `README.md` and ORCID/version
  metadata to `CITATION.cff`.

## 2026-11-26 — Claim wording corrected after the archive statement audit

Part of the archive-wide statement audit
([audit log](https://github.com/0thernes/0thernes-research-archive/blob/main/docs/reviews/2026-11-26-statement-audit.md)).
No problem data, scripts or RAG records changed.

- README: replaced the archive banner. It no longer describes the archive as an
  index of "all verified Lean 4 proofs"; it links the archive's `RESULTS.md`,
  says that none of those results is peer reviewed, and says that this
  catalogue contributes no result and solves none of its 16 problems.
- README: problem #03 status now credits the known partial result (string-theory
  state counting for certain supersymmetric extremal black holes, Strominger and
  Vafa 1996) instead of "solved for SUSY extremal".
- README and CITATION.cff: "real and verifiable" and "verified key papers" are
  replaced by what CI actually checks (an identifier or a bibliographic note is
  present); the entries are not expert reviewed.
- README: the layout no longer lists per-problem `papers.md` and
  `physicists.md`, which do not exist; papers and physicists are in each
  problem's `README.md` and `problem.json`.
- Removed local workstation paths from this changelog and from
  `docs/logs/PROJECT_LOG.md`.
- Remaining docs brought in line with the README: AUTHORS.md, ARCHITECTURE.md,
  docs/AI_REVIEW.md, KANBAN.md and the review-request template no longer say
  that citations are "verified" or that no fabricated citation can survive;
  the CI check tests presence of an identifier or note only. Dated notes were
  added to PROJECT_LOG.md, the 2026-06-14 audit, this changelog's 2026-06-14
  entry and the KANBAN ranking log (#03 is not solved in any case).

## 2026-06-14 — Public release: attribution, AI-review framing, #11 ↔ QNM link

- **Made public** on GitHub (was private). Visibility is source-viewing under the
  unchanged proprietary All-Rights-Reserved license; scholarly citation and
  academic review are expressly welcomed (LICENSE §8).
- **Authorship.** Credited **Alexander Donahue** (0thernes) as the human author,
  director, and curator — the Human-in-the-Loop. Added `CITATION.cff`,
  `AUTHORS.md`, and named attribution in `LICENSE`/`NOTICE`/`README`.
- **AI-reviewed meta-analysis, stated honestly.** Added `docs/AI_REVIEW.md` —
  what "AI-reviewed" means here, what has and has **not** been independently
  verified, and a reproducible multi-model (Grok / Gemini / GPT / Claude)
  verification framework.
- **Academic review option.** Added `docs/ACADEMIC_REVIEW_REQUEST.md` (real
  channels + a ready outreach template) and a GitHub issue template
  (`.github/ISSUE_TEMPLATE/academic_review.md`).
- **#11 ↔ simulator cross-link is now concrete.** Problem #11 (no-hair tests /
  black-hole spectroscopy) `simulator_angle` now points at the real
  quasinormal-mode module in the companion simulator (`include/blackhole_ds/qnm/`:
  Leaver CF for Schwarzschild + Kerr, WKB cross-check, `no_hair_signature`).
  READMEs regenerated, RAG rebuilt (584 records), validation green.

## 2026-06-14 — Catalogue enriched to spec: 25 papers + 10 physicists each

- All 16 problems now carry **24-30 real, sourced papers and 10-11 physicists**
  (`metadata.confidence: "researched"`), meeting the "25 top papers / top 10
  physicists each" target. Gathered via a multi-agent paper-search workflow
  (Consensus → arXiv/Semantic Scholar), batched in small waves to avoid rate
  limits; #15 (primordial-BH dark matter) was re-run after a transient socket
  error dropped it on the first pass.
- Every paper carries a real identifier (arXiv/DOI/Consensus URL) **or** a
  bibliographic note; `scripts/apply_enrichment.py` drops any entry lacking both,
  so no fabricated citation can survive. *(Correction 2026-11-26: the gate
  checks presence only, not that an identifier names the cited work.)*
  Physicist records include role, era,
  affiliation, and a contribution summary (the "background, bio, and ideas").
- All 16 READMEs regenerated from `problem.json` (`render_readme.py --force`).
- Rebuilt `rag/INDEX.jsonl`: **584 records** (16 problems + ~410 papers + ~160
  physicists), each truth-tier-tagged. Validation + CI green.

## 2026-06-14 — All 16 problems populated + RAG + moved to a permanent workspace

- Completed all 16 problem entries: each `problems/NN-slug/` now has a full
  `problem.json` (schema-validated) and a `README.md`. #01-#04 have hand-authored
  narrative articles; #05-#16 are rendered from `problem.json` by the new
  `scripts/render_readme.py` (source-of-truth → narrative, like the RAG build).
- Added `scripts/render_readme.py` (`--force` regenerates all; default fills
  only missing READMEs, preserving hand-authored ones).
- Rebuilt `rag/INDEX.jsonl`: **198 records** (16 problems + ~90 papers +
  ~90 physicists), each truth-tier-tagged. Validation green.
- Citations are real (arXiv/DOI/bibliographic notes); paper/physicist lists are
  honestly marked as curated seeds (the "25 papers / 10 physicists each"
  aspiration is recorded per problem, slated for sourced enrichment).
- Repository relocated from a temporary local workspace to its permanent local
  development location, next to the simulator project.

## 2026-06-14 — Repository created

- Scaffolded the unsolved-black-hole-problems catalogue: README master ranked
  list, PHILOSOPHY (epistemic charter + truth tiers), ARCHITECTURE, schema/ERD,
  `validate.py`, `build_rag.py`, GitHub Actions CI, KANBAN, proprietary LICENSE.
- Seeded 16 major open problems (#01 spacetime singularities → #16 mass gaps),
  each with a precise statement, originator(s), first-posed date, history, key
  ideas, ranking rationale, status, and an honest `seed` coverage note.
- Generated the initial RAG corpus `rag/INDEX.jsonl` (problem / paper /
  physicist records, truth-tier-tagged).
- Honesty stance fixed from the start: catalogue-only, no fabricated citations,
  no claims of solving open problems. Private repo (not published).
