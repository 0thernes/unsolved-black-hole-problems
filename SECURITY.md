# Security policy

## Supported versions

| Version | Supported |
|---|---|
| `0.1.x` (latest `main`) | yes |
| older commits | no |

## Reporting a vulnerability

Please do not open a public issue for security or data-integrity vulnerabilities.
Use GitHub private vulnerability reporting:

`https://github.com/0thernes/unsolved-black-hole-problems/security/advisories/new`

Or email `0_0@0thernes.art` with the affected path, reproduction steps, and expected impact.
Expect an acknowledgement within 7 days. This is a one-person independent research repository,
so fixes ship on a best-effort basis.

## Scope

This repository is a static research catalogue (JSON, Markdown, JSONL RAG index, and local Python
validation/build scripts) with no hosted server, user accounts, secrets, or personal data.
Security-relevant concerns are primarily:

- Secret hygiene (no credentials, tokens, or `.env` files committed).
- Supply-chain safety in GitHub Actions workflows and Python helper scripts (`scripts/`).
- Integrity of the schema validation and RAG build scripts against malformed JSON inputs.

Scientific corrections, citation fixes, and ranking critiques are welcomed as public issues using
the academic review template (`docs/ACADEMIC_REVIEW_REQUEST.md`).
