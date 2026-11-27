"""Automated catalogue verification and negative tests (Build Standard A09, B05, B06).

Run: python -m unittest discover -s tests -p "test_*.py" -v
"""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROBLEMS_DIR = ROOT / "problems"
SCHEMA_PATH = ROOT / "schema" / "problem.schema.json"
RAG_PATH = ROOT / "rag" / "INDEX.jsonl"

try:
    import jsonschema
except ImportError:  # optional locally; installed in CI
    jsonschema = None


class TestCatalogue(unittest.TestCase):
    def test_validate_script_passes(self) -> None:
        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Catalogue validation passed.", r.stdout)

    def test_exact_problem_count_and_zero_solved(self) -> None:
        dirs = sorted(p for p in PROBLEMS_DIR.iterdir() if p.is_dir())
        self.assertEqual(len(dirs), 16)
        ranks = []
        for d in dirs:
            data = json.loads((d / "problem.json").read_text(encoding="utf-8"))
            ranks.append(data["rank"])
            # Catalogue solves 0/16 open problems; status enum never admits "solved".
            self.assertNotEqual(data["status"], "solved")
            self.assertIn(
                data["status"],
                {
                    "open",
                    "partially-solved",
                    "open-with-recent-progress",
                    "open-observational",
                    "contested",
                },
            )
        self.assertEqual(ranks, list(range(1, 17)))

    def test_rag_index_exact_counts_and_determinism(self) -> None:
        committed = RAG_PATH.read_text(encoding="utf-8")
        lines = committed.splitlines()
        counts: dict[str, int] = {}
        for ln in lines:
            rec = json.loads(ln)
            kind = rec["type"]
            counts[kind] = counts.get(kind, 0) + 1
        self.assertEqual(len(lines), 584)
        self.assertEqual(counts, {"problem": 16, "paper": 407, "physicist": 161})

        # Deterministic rebuild matches committed rag/INDEX.jsonl byte-for-byte.
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_rag  # noqa: E402

        rebuilt = "".join(
            json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
            for r in build_rag.records()
        )
        self.assertEqual(rebuilt, committed)

    def test_version_consistency(self) -> None:
        ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(ver, r"^\d+\.\d+\.\d+$")
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f'version: "{ver}"', citation)
        self.assertIn(f"## [{ver}]", changelog)

    def test_negative_schema_rejects_solved_status_and_missing_fields(self) -> None:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        sample = json.loads(
            (PROBLEMS_DIR / "01-spacetime-singularities" / "problem.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertNotIn("solved", schema["properties"]["status"]["enum"])
        if jsonschema is None:
            self.skipTest("jsonschema not installed locally")
        validator = jsonschema.Draft202012Validator(schema)

        bad_status = copy.deepcopy(sample)
        bad_status["status"] = "solved"
        self.assertTrue(list(validator.iter_errors(bad_status)))

        missing_statement = copy.deepcopy(sample)
        del missing_statement["statement"]
        self.assertTrue(list(validator.iter_errors(missing_statement)))

        bad_slug = copy.deepcopy(sample)
        bad_slug["slug"] = "NOT_A_VALID_SLUG"
        self.assertTrue(list(validator.iter_errors(bad_slug)))

    def test_negative_citation_integrity_rule(self) -> None:
        """Every committed paper must carry a non-empty identifier or note."""
        for d in sorted(p for p in PROBLEMS_DIR.iterdir() if p.is_dir()):
            data = json.loads((d / "problem.json").read_text(encoding="utf-8"))
            for paper in data.get("papers", []):
                ident = paper.get("identifier") or {}
                note = paper.get("note") or ""
                self.assertTrue(
                    bool(ident) or bool(note.strip()),
                    f"{d.name}: paper {paper.get('title')!r} lacks identifier and note",
                )


if __name__ == "__main__":
    unittest.main()
