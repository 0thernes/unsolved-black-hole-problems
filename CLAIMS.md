# Claims ledger

Every verifiable claim made by `unsolved-black-hole-problems` maps to the command and test that
checks it and the observation that would prove it wrong. No row, no claim.
(Build Standard v1.2.0: B04, B05, B42.)

## Open-problem resolution status (explicit)

- **Open black-hole problems solved by this repository:** **0 / 16**. Every entry (`01` through `16`)
  catalogues a genuinely open problem in physics (where partial historical results exist in the
  literature, such as Strominger and Vafa 1996 for certain supersymmetric extremal black holes in
  problem `#03`, they are attributed to the original published authors and not claimed as a general
  resolution).
- **Cross-atlas scope:** This catalogue (`0TH-DISC-006`) contributes **0 / 1,900** solutions to the
  companion `unsolved-problems-mega-atlas` (`0TH-BUILD-007`) and **0** new physics results to the
  `0thernes-research-archive` results list.

## Verified catalogue and pipeline claims

| ID | Claim | Where it appears | Command | Test | Refuted if | Last verified value | Date | Status |
|---|---|---|---|---|---|---|---|---|
| C01 | The catalogue contains 16 contiguous ranked open black-hole problems (`01`..`16`), each with `problem.json` and `README.md`, linked in `README.md` | `README.md` | `python scripts/validate.py` | `tests/test_catalogue.py` | Any folder lacks `problem.json`/`README.md`, ranks have gaps/duplicates, or `README.md` omits any folder link | 16 problems (`01`..`16`), 0 errors | 2026-11-27 | verified |
| C02 | Every `problems/*/problem.json` conforms to `schema/problem.schema.json` (Draft 2020-12) and carries truth-tier labels and a non-empty `metadata.coverage_note` | `README.md`, `ARCHITECTURE.md` | `python scripts/validate.py` | `tests/test_catalogue.py` | `jsonschema.Draft202012Validator` reports any schema error or empty `coverage_note` | 16/16 valid | 2026-11-27 | verified |
| C03 | Every listed paper entry carries either a non-empty `identifier` object (arXiv, DOI, URL) or an explicit `note` (presence check only — not bibliographic verification) | `README.md`, `CITATION.cff`, `docs/AI_REVIEW.md` | `python scripts/validate.py` | `tests/test_catalogue.py` | Any paper entry has an empty `identifier` and empty `note` and still passes validation | 407 papers checked, 0 violations | 2026-11-27 | verified |
| C04 | `scripts/build_rag.py` deterministically reproduces the committed `rag/INDEX.jsonl` byte-for-byte with 584 records (16 problem, 407 paper, 161 physicist) | `README.md`, `ARCHITECTURE.md`, `CHANGELOG.md` | `python scripts/build_rag.py && git diff --exit-code -- rag/INDEX.jsonl` | `tests/test_catalogue.py` | Rebuilding `rag/INDEX.jsonl` produces any diff or a different record breakdown | 584 records (`problem`: 16, `paper`: 407, `physicist`: 161), 0 diff | 2026-11-27 | verified |
| C05 | No problem entry in the catalogue claims to be solved (`status` is open in all 16 entries) | `README.md`, `PHILOSOPHY.md` | `python -m unittest discover -s tests -p "test_*.py"` | `tests/test_catalogue.py` | Any `problem.json` sets `status` to solved/closed or claims this repository resolved an open problem | 0 / 16 solved | 2026-11-27 | verified |

## Not claimed

- This repository does **not** solve any of the 16 black-hole problems (0/16) or any of the 1,900
  open problems in the companion mega-atlas (0/1,900).
- The mechanical check in `scripts/validate.py` checks **presence** of an identifier or note only;
  it does **not** prove that every citation identifier resolves to the exact cited title, authors,
  year, or page number.
- The entries have **not** been peer-reviewed by human physicists or independently audited across
  multiple AI models (see `docs/AI_REVIEW.md`).

## What would prove us wrong (Falsification)

Any of the following observations falsifies a claim in this repository (Build Standard B42):

1. `python scripts/validate.py` exits non-zero on a clean checkout (`C01`, `C02`, `C03`).
2. `python scripts/build_rag.py` produces a non-empty `git diff -- rag/INDEX.jsonl` or fails to
   reproduce identical bytes on two consecutive runs (`C04`).
3. A negative test supplying a `problem.json` with a missing required field, non-contiguous rank,
   or a paper lacking both `identifier` and `note` is accepted by the schema/validator (`C02`, `C03`).
4. Any problem entry claims a resolution to an open physics problem or presents a conjecture as
   settled physical fact (`C05`).
5. An external bibliographic check finds a broken DOI/arXiv ID or misattributed author/year in any
   `problem.json` — while not contradicting the mechanical presence check `C03`, it is a real
   catalogue `error` to be logged and corrected immediately via issue/commit.
