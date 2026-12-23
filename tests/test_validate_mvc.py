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
            ok_doc = VALID_APPROVED_DOC.replace("mvc_status: 'APPROVED'", "mvc_status: 'DENIED'").replace(
                "prd_ready: 'true'", "prd_ready: 'false'"
            )
            _write_utf8(p, ok_doc)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertEqual(findings, [])

            bad_doc = VALID_APPROVED_DOC.replace("mvc_status: 'APPROVED'", "mvc_status: 'DENIED'")
            _write_utf8(p, bad_doc)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

    def test_conditional_requires_frozen_zones_and_conditional_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "mvc.md"
            bad1 = VALID_APPROVED_DOC.replace(
                "mvc_status: 'APPROVED'", "mvc_status: 'CONDITIONALLY_APPROVED'"
            ).replace("prd_ready: 'true'", "prd_ready: 'conditional'")
            _write_utf8(p, bad1)
            findings, _ = validate_mvc.validate_mvc_file(str(p))
            self.assertIn("GATE_CONSISTENCY", self._rules(findings, "ERROR"))

            bad2 = VALID_APPROVED_DOC.replace(
                "mvc_status: 'APPROVED'", "mvc_status: 'CONDITIONALLY_APPROVED'"
            ).replace("frozen_zones: []", "frozen_zones: ['pending-x']")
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
            denied_doc = VALID_APPROVED_DOC.replace("mvc_status: 'APPROVED'", "mvc_status: 'DENIED'").replace(
                "prd_ready: 'true'", "prd_ready: 'false'"
            )
            _write_utf8(mvc_path, denied_doc)
            _write_utf8(contracts / "TEMPLATE-task.md", "---\nstatus: 'verified'\n---\n")
            _write_utf8(contracts / "draft-task.md", "---\nstatus: 'draft'\n---\n")
            findings, _ = validate_mvc.validate_mvc_file(str(mvc_path), contracts_dir=str(contracts))
            self.assertNotIn("GATE_BLOCKED", self._rules(findings, "ERROR"))

            _write_utf8(contracts / "active-task.md", "---\nstatus: 'verified'\n---\n")
            findings, _ = validate_mvc.validate_mvc_file(str(mvc_path), contracts_dir=str(contracts))
            self.assertIn("GATE_BLOCKED", self._rules(findings, "ERROR"))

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
