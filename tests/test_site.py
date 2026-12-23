"""Checks for the static GitHub Pages guide under site/."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_INDEX = REPO_ROOT / "site" / "index.html"
SITE_NOJEKYLL = REPO_ROOT / "site" / ".nojekyll"


class _TagBalanceChecker(HTMLParser):
    VOID = {"meta", "link", "input", "br", "hr", "img"}

    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in self.VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"Unexpected closing tag </{tag}> (stack tail: {self.stack[-3:]})")
            return
        self.stack.pop()


class TestSite(unittest.TestCase):
    def test_required_files_exist_without_bom(self) -> None:
        self.assertTrue(SITE_INDEX.is_file(), "site/index.html missing")
        self.assertTrue(SITE_NOJEKYLL.is_file(), "site/.nojekyll missing")
        raw = SITE_INDEX.read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "site/index.html must not start with UTF-8 BOM")
        text = raw.decode("utf-8")
        self.assertIn("<!DOCTYPE html>", text)

    def test_required_sections_and_controls_present(self) -> None:
        text = SITE_INDEX.read_text(encoding="utf-8")
        required_tokens = (
            'id="btn-aud-nontech"',
            'id="btn-aud-tech"',
            'id="btn-lang-es"',
            'id="btn-lang-en"',
            'id="simulator"',
            'id="example"',
            'id="ecosystem"',
            'id="faq"',
            "Clínica Norte",
            "Acme Clinic",
            "DENEGADO",
            "APROBADO_CONDICIONAL",
            "APROBADO",
            "CONDITIONALLY_APPROVED",
            "https://github.com/google/elephant-goldfish-model",
            "https://github.com/MauricioPerera/KDD",
            "https://github.com/MauricioPerera/ccdd",
        )
        for token in required_tokens:
            self.assertIn(token, text, f"Missing expected token in site/index.html: {token}")

    def test_no_secret_tokens_in_site(self) -> None:
        text = SITE_INDEX.read_text(encoding="utf-8")
        forbidden = re.compile(r"gho_[A-Za-z0-9]+|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|PRIVATE KEY")
        self.assertIsNone(forbidden.search(text), "Potential secret pattern found in site/index.html")

    def test_html_tag_balance_outside_script(self) -> None:
        text = SITE_INDEX.read_text(encoding="utf-8")
        without_script = re.sub(r"<script\b[^>]*>.*?</script>", "", text, flags=re.DOTALL | re.IGNORECASE)
        without_style = re.sub(r"<style\b[^>]*>.*?</style>", "", without_script, flags=re.DOTALL | re.IGNORECASE)
        parser = _TagBalanceChecker()
        parser.feed(without_style)
        self.assertEqual(parser.errors, [], f"HTML errors: {parser.errors}")
        self.assertEqual(parser.stack, [], f"Unclosed HTML tags: {parser.stack}")


if __name__ == "__main__":
    unittest.main()
