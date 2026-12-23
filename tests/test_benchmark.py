import json
import unittest

from benchmark import prompts, score


class TestBenchmark(unittest.TestCase):
    def test_error_types(self):
        row = score.evaluate(["?", "N", "S"] * 4, ["N", "S", "?"] * 4)
        self.assertEqual(row["unsupported"], ["01", "04", "07", "10"])
        self.assertEqual(row["wrong"], ["02", "05", "08", "11"])
        self.assertEqual(row["overblocked"], ["03", "06", "09", "12"])

    def test_bad_predictions(self):
        for invalid in (["S"] * 11, ["N"] * 13, [None] * 12, "?" * 12):
            with self.assertRaises(ValueError):
                score.evaluate(["?"] * 12, invalid)

    def test_paired(self):
        self.assertIsNone(score.paired([True], [True])["p_two_sided"])
        self.assertEqual(score.paired([True] * 3, [False] * 3)["p_two_sided"], 0.25)

    def test_replay(self):
        stored = json.loads((score.ROOT / "results.json").read_text())
        self.assertEqual(score.score(score.ROOT / "run"), stored)

    def test_prompt_isolation(self):
        folder = score.ROOT / "run"
        for project in score.PROJECTS:
            raw = prompts.prompt("deliver-A", folder, project)
            self.assertNotIn("cmv_status", raw)
            draft = (folder / "C" / (project + ".md")).read_text(encoding="utf8")
            review = prompts.prompt("review", folder, project)
            self.assertTrue(review.endswith(draft))
            self.assertNotIn("key.json", review)
