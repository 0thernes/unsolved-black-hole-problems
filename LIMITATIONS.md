# Limitations

Honest limits of `unsolved-black-hole-problems` (`0TH-DISC-006`). Overclaiming costs more
credibility than any limitation. (Build Standard v1.2.0: B41.)

## Scope and epistemic limits

- **Solves 0 / 16 open problems** (and contributes 0 / 1,900 solutions to the companion
  `unsolved-problems-mega-atlas`). This repository is a structured literature catalogue and RAG
  corpus, not original theoretical physics.
- **Not peer-reviewed by human academics.** Content was drafted with AI assistance (Anthropic
  Claude / Claude Code and multi-agent literature search) under Alexander Stephen Donahue's
  direction and curation. No outside physicist has formally reviewed the entries yet (see
  [docs/ACADEMIC_REVIEW_REQUEST.md](docs/ACADEMIC_REVIEW_REQUEST.md)).
- **Single-model review only so far.** The multi-model (Grok / Gemini / GPT / Claude) verification
  protocol in [docs/AI_REVIEW.md](docs/AI_REVIEW.md) is a documented reproducible method, not a
  completed multi-model audit.
- **Citation check tests presence, not bibliographic truth.** `scripts/validate.py` verifies that
  each paper carries an `identifier` object or a `note` string. It does **not** dereference DOIs or
  arXiv IDs over the network or verify that every title, author list, and publication year matches
  the upstream paper verbatim.
- **Ranking is editorial judgment.** Ordering problems `#01` to `#16` blends depth, age, and
  tractability ([PHILOSOPHY.md](PHILOSOPHY.md)). Reasonable physicists would rank several entries
  differently.
- **Proprietary source-viewing license.** `LICENSE` reserves all rights while welcoming scholarly
  citation and review (`LICENSE` §8). That restricts third-party redistribution or derivative builds
  without written permission.

## Not tested

- Live network resolution of the 407 paper DOIs, arXiv IDs, and URLs is not run in CI.
- Downstream embedding quality or retrieval recall of `rag/INDEX.jsonl` is not benchmarked.
- Files under `scratch/` are exploratory scripts and data snapshots, not covered by CI validation.

## Platforms

| OS | Status |
|---|---|
| Linux | Tested in GitHub Actions CI (`ubuntu-latest`, Python 3.12, `jsonschema` installed) |
| Windows | Tested locally (Windows 11, Python 3.12, `validate.py`, `build_rag.py`, `tests/test_catalogue.py`) |
| macOS | Untested (pure Python stdlib + `jsonschema`; expected to work, not verified) |

## Sample sizes and statistics

No statistical claims. Counts reported (`16` problems, `407` papers, `161` physicists, `584` RAG
records) are exact deterministic tallies over the committed JSON files.

## Literal versus metaphor

| Term used | Literal meaning | Metaphor or marketing? |
|---|---|---|
| "AI-reviewed meta-analysis" | Literature catalogue assembled and checked with AI assistance under human direction, with mechanical schema and identifier-presence checks | Partly descriptive — **not** a formal systematic review or statistical meta-analysis, and not human peer-reviewed (see `docs/AI_REVIEW.md`) |
| "research-grade" | Structured JSON Schema + truth-tier labels + sourced references | Editorial aspiration — entries still require expert academic review |
| "no fabricated citations" (historical phrasing, corrected 2026-11-26) | Policy goal; mechanically enforced only as presence of an identifier or note | Historical overstatement corrected on 2026-11-26; see `CHANGELOG.md` |
| Problem `#03` "solved for SUSY extremal" (historical phrasing, corrected 2026-11-26) | String-theory microstate counting reproduced the Bekenstein–Hawking area law for certain supersymmetric extremal black holes (Strominger & Vafa 1996); the general problem remains open | Historical shorthand corrected on 2026-11-26; see `README.md` and `CHANGELOG.md` |

## Corrections to past claims

See the `2026-11-26` statement-audit entry in [CHANGELOG.md](CHANGELOG.md) for all wording
corrections applied across `README.md`, `CITATION.cff`, `AUTHORS.md`, `ARCHITECTURE.md`,
`docs/AI_REVIEW.md`, and `KANBAN.md`.
