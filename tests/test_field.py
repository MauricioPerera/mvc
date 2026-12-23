import json
import unittest
from pathlib import Path
import subprocess
import sys

from benchmark.field import field


class TestField(unittest.TestCase):
    def test_replay(self):
        result = field.replay()
        self.assertEqual(result, field.load(field.ROOT / "results.json"))
        for model in result["models"].values():
            self.assertEqual(model["stable"]["totals"]["prior"], model["candidate"]["totals"]["prior"])
            for arm in model.values():
                for row in arm["cases"].values():
                    self.assertEqual(row["added"] + row["repeated"] + row["unmatched"], 4)
                    self.assertEqual(row["prior"] + row["added"], row["final"])

    def test_duplicates_and_signs(self):
        common = {m: {k: [1,2,2,0] for k in field.CASES} for m in field.MODELS}
        last = {s: {k: [1,0,0,3 if s.endswith("candidate") else 1] for k in field.CASES}
                for s in field.streams(3)}
        result = field.aggregate([common, common, last])
        self.assertEqual(result["mean_difference"], 1)
        self.assertEqual(result["p_two_sided"], 2/64)

    def test_documents(self):
        files = list(field.RUN.glob("*/*.md"))
        self.assertEqual(len(files),36)
        self.assertEqual(len(list(field.RUN.glob("*/*.review.txt"))),12)
        validator = Path(__file__).resolve().parents[1] / "scripts/validate_mvc.py"
        result = subprocess.run([sys.executable, validator, field.RUN, "--strict", "--json"],
                                encoding="utf8", capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout)
        self.assertEqual(json.loads(result.stdout)["summary"]["file_count"],36)

    def test_sensitivity(self):
        result = subprocess.run([sys.executable, field.ROOT / "sensitivity.py"],
                                encoding="utf8", capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), field.load(field.ROOT / "sensitivity.json"))

    def test_repeated_questions(self):
        lookup = {}
        for n in (1,2,3):
            ids = field.answers(n)
            for stream in field.streams(n):
                questions = field.load(field.RUN / stream / f"q{n}.json")
                for case in field.CASES:
                    for q, rule in zip(questions[case], ids[stream][case]):
                        self.assertEqual(lookup.setdefault((case,q),rule), rule)
