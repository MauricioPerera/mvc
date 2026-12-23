"""Run with python -m unittest discover -s tests/browser -v after installing Playwright and Chromium."""
from pathlib import Path
import os
import shutil
import unittest

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = "https://guide.test/"


class GuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        binary = None if os.getenv("GITHUB_ACTIONS") else shutil.which("chromium")
        cls.browser = pw.chromium.launch(executable_path=binary)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.p = self.browser.new_page(reduced_motion="reduce")
        self.addCleanup(self.p.close)
        self.p.route(URL + "**", lambda route: route.fulfill(path=ROOT / "site/index.html"))
        self.p.goto(URL + "?mode=tech")

    def test_mobile_width(self):
        for lang in ("es", "en"):
            self.p.click("#btn-lang-" + lang)
            for width in (320, 390, 768):
                with self.subTest(lang=lang, width=width):
                    self.p.set_viewport_size({"width": width, "height": 844})
                    self.assertEqual(self.p.evaluate("document.documentElement.scrollWidth"), width)
                    self.assertTrue(self.p.evaluate("""() => [...document.querySelectorAll('.step')]
                        .every(el => el.getBoundingClientRect().right <= innerWidth)"""))

    def test_simulator_requires_explicit_input(self):
        self.assertEqual(self.p.locator("#sim-checks :checked").count(), 0)
        self.assertIn("Pendiente", self.p.inner_text("#sim-verdict"))
        expected = ["DENEGADO"] * 3 + ["APROBADO", "APROBADO_CONDICIONAL"]
        for n, verdict in enumerate(expected, 1):
            self.p.check(f"#sim-c{n}")
            self.assertEqual(self.p.inner_text("#sim-verdict"), verdict)
        self.p.click("#btn-lang-en")
        self.assertEqual(self.p.inner_text("#sim-verdict"), "CONDITIONALLY_APPROVED")

    def test_anchor_headings_clear_header(self):
        self.p.set_viewport_size({"width": 390, "height": 844})
        self.p.goto(URL + "?mode=tech#how")
        self.p.wait_for_function("document.querySelector('#how h2').getBoundingClientRect().top < 844")
        self.assertGreaterEqual(self.p.locator("#how h2").bounding_box()["y"],
                                self.p.locator("header").bounding_box()["height"])
        for width in (320, 390, 768, 1440):
            self.p.set_viewport_size({"width": width, "height": 844})
            for target in ("example", "simulator", "how"):
                with self.subTest(width=width, target=target):
                    self.p.evaluate("id => document.getElementById(id).scrollIntoView()", target)
                    top = self.p.locator(f"#{target} h2").bounding_box()["y"]
                    self.assertGreaterEqual(top, self.p.locator("header").bounding_box()["height"])
                    self.assertLess(top, 844)

    def test_copy_matches_canonical_examples(self):
        self.p.evaluate("""Object.defineProperty(navigator, 'clipboard', {
            value: {writeText: async text => {window.copied = text}}})""")
        for lang, name in (("es", "cmv"), ("en", "mvc")):
            self.p.click("#btn-lang-" + lang)
            self.p.click("#tab-markdown")
            self.p.click("#btn-copy")
            doc = (ROOT / f"examples/{lang}/knowledge/{name}.md").read_text(encoding="utf8")
            self.assertEqual(self.p.evaluate("window.copied"), doc)
            self.assertEqual(self.p.text_content("#ex-markdown"), doc)
            count = len(doc.split("---", 2)[2].split())
            self.assertIn(str(count), self.p.inner_text("#ex-sub"))
            self.assertIn(str(count), self.p.text_content("#ex-readable .pill"))

    def test_accessible_controls(self):
        for selected, other in (("btn-aud-nontech", "btn-aud-tech"),
                                ("btn-lang-en", "btn-lang-es"), ("tab-markdown", "tab-readable")):
            self.p.focus("#" + selected)
            self.p.keyboard.press("Space")
            self.assertEqual(self.p.get_attribute("#" + selected, "aria-pressed"), "true")
            self.assertEqual(self.p.get_attribute("#" + other, "aria-pressed"), "false")
        self.assertEqual(self.p.get_attribute("#sim-verdict", "role"), "status")
        self.p.click("#btn-lang-es")
        self.assertEqual(self.p.get_attribute("#btn-lang-es", "aria-pressed"), "true")
        self.assertEqual(self.p.get_by_role("group", name="Idioma").count(), 1)

    def test_copy_failure_offers_manual_selection(self):
        self.p.evaluate("""() => {
            Object.defineProperty(navigator, 'clipboard', {value: null})
            document.execCommand = () => false
        }""")
        self.p.click("#btn-copy")
        self.assertNotIn("✓", self.p.inner_text("#btn-copy"))
        self.assertIn("manual", self.p.inner_text("#copy-status"))
        self.assertTrue(self.p.is_visible("#ex-markdown"))
        self.assertEqual(self.p.evaluate("getSelection().toString()").strip(),
                         self.p.text_content("#ex-markdown").strip())
        self.p.evaluate("document.execCommand = () => true")
        self.p.click("#btn-copy")
        self.assertIn("Copiado", self.p.inner_text("#copy-status"))
