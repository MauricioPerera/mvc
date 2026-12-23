"""Unit tests for scripts/validate_mvc.py (stdlib unittest)."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = REPO_ROOT / "scripts" / "validate_mvc.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import validate_mvc  # noqa: E402


VALID_APPROVED_DOC = """---
type: 'Concept'
title: 'MVC — Sample Project'
description: 'Hard Frame v2.0 for a sample project.'
tags: ['mvc', 'discovery', 'hard-frame']
mvc_version: '2.0'
mvc_status: 'APPROVED'
owner: 'Product Owner'
updated: '2026-12-23'
gate:
  outcome_mode: 'binary'
  prd_ready: 'true'
  frozen_zones: []
---

# MVC · Sample Project

## 0. Validated Decisions
- `[2026-12-23 · Product Owner]` Scope locked for v1.

## 1. Objective (Outcome)
- **Current state:** Manual spreadsheet tracking.
- **Desired state:** Automated daily report.
- **Criterion (`binary`):** Operator receives one verified report daily.

## 2. Scope
- **IN-SCOPE:** Daily report export.
- **OUT-OF-SCOPE:** Billing and notifications.
- **Edge cases:** Empty days still emit a zero-row report.
- **Depth:** `Production`

## 3. Constraints & Frozen Zones
- **Hard Constraints:** Read-only database credentials.
- **Frozen zones:** None.

## 4. Proof of Done
- **Positive:** Report generated for sample day.
- **Negative:** Write query rejected.

## 5. Evidence Annexes
- None.

## 6. Gatekeeper Verdict
- `APPROVED`
"""


VALID_DENIED_DOC = VALID_APPROVED_DOC.replace("APPROVED", "DENIED").replace("prd_ready: 'true'", "prd_ready: 'false'")


def _write_utf8(path: Path, content: str, *, bom: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    enc = "utf-8-sig" if bom else "utf-8"
    path.write_text(content, encoding=enc)


class TestValidateMvc(unittest.TestCase):
    def _run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(VALIDATOR), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def _rules(self, findings: list[dict[str, str]], level: str | None = None) -> set[str]:
        return {f["rule"] for f in findings if level is None or f["level"] == level}

    def test_examples_pass_strict(self) -> None:
        for rel in ("examples/en/knowledge/mvc.md", "examples/es/knowledge/cmv.md"):
            res = self._run_cli(str(REPO_ROOT / rel), "--strict")
            self.assertEqual(res.returncode, 0, f"{rel} failed:\n{res.stdout}\n{res.stderr}")

    def test_templates_require_allow_placeholders(self) -> None:
        for rel in ("templates/mvc.md", "templates/cmv.es.md"):
            res_ok = self._run_cli(str(REPO_ROOT / rel), "--allow-placeholders", "--strict")
            self.assertEqual(res_ok.returncode, 0, f"{rel} failed with --allow-placeholders:\n{res_ok.stdout}")
            res_fail = self._run_cli(str(REPO_ROOT / rel))
            self.assertEqual(res_fail.returncode, 1)
            self.assertIn("PLACEHOLDER", res_fail.stdout)

    def test_approved_valid_and_invalid_frozen_zones(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            _write_utf8(p, VALID_APPROVED_DOC)
            findings, meta = validate_mvc.validate_mvc_file(str(p))
            self.assertEqual(findings, [])
            self.assertEqual(meta["status"], "APPROVED")

            bad = VALID_APPROVED_DOC.replace("frozen_zones: []", "frozen_zones: ['open-item']")
            _write_utf8(p, bad)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

    def test_denied_consistency(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            _write_utf8(p, VALID_DENIED_DOC)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertEqual(findings, [])

            bad_doc = VALID_APPROVED_DOC.replace("APPROVED", "DENIED")
            _write_utf8(p, bad_doc)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

    def test_conditional_requires_frozen_zones_and_conditional_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            bad1 = VALID_APPROVED_DOC.replace("APPROVED", "CONDITIONALLY_APPROVED").replace("prd_ready: 'true'", "prd_ready: 'conditional'")
            _write_utf8(p, bad1)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

            bad2 = VALID_APPROVED_DOC.replace("APPROVED", "CONDITIONALLY_APPROVED").replace("frozen_zones: []", "frozen_zones: ['pending-x']")
            _write_utf8(p, bad2)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

    def test_type_and_tags_rules(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            _write_utf8(p, VALID_APPROVED_DOC.replace("type: 'Concept'", "type: 'MVC'"))
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("TYPE", self._rules(findings, "ERROR"))

            _write_utf8(p, VALID_APPROVED_DOC.replace("tags: ['mvc', 'discovery', 'hard-frame']", "tags: ['MVC', 'discovery']"))
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("TAGS", self._rules(findings, "ERROR"))

            _write_utf8(p, VALID_APPROVED_DOC.replace("tags: ['mvc', 'discovery', 'hard-frame']", "tags: ['discovery', 'spec']"))
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("TAGS", self._rules(findings, "ERROR"))

    def test_multiline_yaml_list_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            doc = VALID_APPROVED_DOC.replace(
                "tags: ['mvc', 'discovery', 'hard-frame']",
                "tags:\n  - mvc\n  - discovery",
            )
            _write_utf8(p, doc)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("FM_SYNTAX", self._rules(findings, "ERROR"))

    def test_missing_section_and_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            doc = VALID_APPROVED_DOC.replace("## 4. Proof of Done", "## Proof of Done").replace(
                "OUT-OF-SCOPE", "Exclusions"
            )
            _write_utf8(p, doc)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            rules = self._rules(findings, "ERROR")
            self.assertIn("SECTION", rules)
            self.assertIn("SCOPE", rules)

    def test_length_warning_and_strict_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            long_doc = VALID_APPROVED_DOC + "\n" + ("word " * 120)
            _write_utf8(p, long_doc)

            res_normal = self._run_cli(str(p), "--max-words", "100")
            self.assertEqual(res_normal.returncode, 0)
            self.assertIn("WARNING [LENGTH]", res_normal.stdout)

            res_strict = self._run_cli(str(p), "--max-words", "100", "--strict")
            self.assertEqual(res_strict.returncode, 1)

    def test_utf8_bom_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            _write_utf8(p, VALID_APPROVED_DOC, bom=True)
            res = self._run_cli(str(p), "--strict")
            self.assertEqual(res.returncode, 1)
            self.assertIn("WARNING [BOM]", res.stdout)

    def test_internal_non_md_link_and_orphan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kb = Path(tmp) / "knowledge"
            _write_utf8(kb / "index.md", "# Index\n\n(no links)\n")
            _write_utf8(kb / "data.csv", "a,b\n1,2\n")
            doc = VALID_APPROVED_DOC + "\n- Bad link: [csv](./data.csv)\n"
            _write_utf8(kb / "mvc.md", doc)
            findings, _ = validate_mvc.validate_mvc_file(str(kb / "mvc.md"))
            rules = self._rules(findings, "ERROR")
            self.assertIn("LINK", rules)
            self.assertIn("ORPHAN", rules)

    def test_contracts_dir_blocks_non_draft_when_denied(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mvc_path = root / "mvc.md"
            contracts = root / "contracts"
            _write_utf8(mvc_path, VALID_DENIED_DOC)
            _write_utf8(contracts / "TEMPLATE-task.md", "---\nstatus: 'verified'\n---\n")
            _write_utf8(contracts / "draft-task.md", "---\nstatus: 'draft'\n---\n")
            findings, _ = validate_mvc.validate_mvc_file(str(mvc_path), contracts_dir=str(contracts))
            self.assertNotIn("GATE_BLOCKED", self._rules(findings, "ERROR"))

            _write_utf8(contracts / "active-task.md", "---\nstatus: 'verified'\n---\n")
            findings, _ = validate_mvc.validate_mvc_file(str(mvc_path), contracts_dir=str(contracts))
            self.assertIn("GATE_BLOCKED", self._rules(findings, "ERROR"))

    def _check_doc(self, doc: str) -> set[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mvc.md"
            _write_utf8(path, doc)
            findings, _ = validate_mvc.validate_mvc_file(str(path))
            return self._rules(findings, "ERROR")

    def test_denied_requires_explicit_draft_contract(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_utf8(root / "mvc.md", VALID_DENIED_DOC)
            for content in ("# Task", "---\nstatus: draft", "---\ntitle: Task\n---"):
                with self.subTest(content=content):
                    _write_utf8(root / "contracts/task.md", content)
                    findings, _ = validate_mvc.validate_mvc_file(
                        str(root / "mvc.md"), contracts_dir=str(root / "contracts")
                    )
                    self.assertEqual(self._rules(findings), {"GATE_BLOCKED"})

    def test_verdict_must_match_frontmatter(self) -> None:
        for verdict in ("DENIED", "**Estado:** `DENEGADO`", "**Status:** `DENIED`", "", "APPROVED\n- DENIED"):
            with self.subTest(verdict=verdict):
                doc = VALID_APPROVED_DOC.replace("`APPROVED`", verdict)
                self.assertEqual(self._check_doc(doc), {"GATE_CONSISTENCY"})
        doc = VALID_APPROVED_DOC.replace("`APPROVED`", "**Estado:** `APROBADO`")
        self.assertEqual(self._check_doc(doc), set())

    def test_bilingual_status_aliases_must_agree(self) -> None:
        for alias, expected in (("DENEGADO", {"GATE_CONSISTENCY"}), ("APROBADO", set())):
            with self.subTest(alias=alias):
                doc = VALID_APPROVED_DOC.replace("mvc_status:", f"cmv_status: '{alias}'\nmvc_status:")
                self.assertEqual(self._check_doc(doc), expected)

    def test_frozen_zone_identifiers(self) -> None:
        doc = VALID_APPROVED_DOC.replace("APPROVED", "CONDITIONALLY_APPROVED").replace(
            "prd_ready: 'true'", "prd_ready: 'conditional'"
        )
        for zones in ("['']", "['  ']", "['valid', ' ']", "[[]]"):
            with self.subTest(zones=zones):
                self.assertEqual(self._check_doc(doc.replace("zones: []", "zones: " + zones)), {"GATE"})
        self.assertEqual(self._check_doc(doc.replace("zones: []", "zones: ['valid']")), set())

    def test_canonical_spec_frontmatter(self) -> None:
        spec = (REPO_ROOT / "docs/SPEC-v2.0.md").read_text(encoding="utf-8")
        header = spec.split("```yaml\n", 1)[1].split("```", 1)[0]
        body = VALID_APPROVED_DOC.split("---", 2)[2].replace("APPROVED", "CONDITIONALLY_APPROVED")
        self.assertEqual(self._check_doc(header + body), set())

    def test_quoted_hashes_survive_comments(self) -> None:
        data, _, _ = validate_mvc.parse_frontmatter(
            """---
title: 'Owner''s #1' # comment
tags: ["team #1", 'mvc'] # comment
---"""
        )
        self.assertEqual(data, {"title": "Owner's #1", "tags": ["team #1", "mvc"]})

    def test_bad_inputs_preserve_batch_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_utf8(root / "a.md", VALID_APPROVED_DOC.replace("'binary'", "['binary']"))
            (root / "b.md").write_bytes(b"\xef\xbb\xbf\xff")
            (root / "c.md").write_bytes(b"\xff")
            _write_utf8(root / "d.md", VALID_APPROVED_DOC)
            result = self._run_cli(tmp, "--strict", "--json")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stderr, "")
            report = json.loads(result.stdout)
            self.assertFalse(report["passed"])
            self.assertEqual(report["files"][-1]["status"], "APPROVED")
            self.assertCountEqual([(f["file"], f["rule"]) for f in report["findings"]],
                                  [("a.md", "GATE"), ("b.md", "BOM"), ("b.md", "ENCODING"), ("c.md", "ENCODING")])

    def test_missing_index_for_explicit_and_auto_roots(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for folder, explicit in (("knowledge", False), ("custom", True)):
                kb = Path(tmp) / folder
                _write_utf8(kb / "mvc.md", VALID_APPROVED_DOC)
                findings, _ = validate_mvc.validate_mvc_file(
                    str(kb / "mvc.md"), knowledge_dir=str(kb) if explicit else None
                )
                self.assertEqual(self._rules(findings, "ERROR"), {"ORPHAN"})
        self.assertEqual(self._check_doc(VALID_APPROVED_DOC), set())

    def test_json_output_schema(self) -> None:
        res = self._run_cli(str(REPO_ROOT / "examples/en/knowledge/mvc.md"), "--strict", "--json")
        self.assertEqual(res.returncode, 0)
        payload = json.loads(res.stdout)
        self.assertEqual(set(payload.keys()), {"files", "summary", "findings", "passed"})
        self.assertTrue(payload["passed"])
        self.assertEqual(payload["summary"]["errors"], 0)
        self.assertEqual(payload["summary"]["warnings"], 0)


if __name__ == "__main__":
    unittest.main()
