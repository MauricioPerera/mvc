import json
import unittest

from benchmark.code import evaluate


class CodeBenchmark(unittest.TestCase):
    def test_labels(self):
        for expected, actual, label in [
            (None, 0, "unsupported"), (0, None, "abstain"),
            (None, None, "correct"), (0, 0, "correct"), (0, False, "contract"),
            (100, 99, "wrong"), (None, "error", "contract"),
        ]:
            self.assertEqual(evaluate.classify(expected, actual), label)

    def test_recorded_run(self):
        saved = json.loads((evaluate.ROOT / "results.json").read_text())
        self.assertEqual(evaluate.replay(), saved)
        for row in saved["projects"].values():
            self.assertGreater(row["pending"], 0)
            self.assertLess(row["pending"], row["size"])
            for arm in "ABC":
                self.assertEqual(sum(row[arm]["counts"].values()), row["size"])

    def test_fault_controls(self):
        # Inject three policy defects into temporary copies, never the submissions.
        from pathlib import Path
        import shutil
        import tempfile

        faults = {
            "credito": ("x['plan'] == 'beta' and x['events']", "0", "unsupported"),
            "turnos": ("x['kind'] == 'guardia' and (x['end']-x['start'])%1440 == 360",
                       "360", "unsupported"),
            "portes": ("x['zona'] == 'centro' and x['peso'] == 20000", "2500", "wrong"),
        }
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "trial"
            for group in "ABC":
                shutil.copytree(evaluate.ROOT / group, folder / group)
            for project, (condition, value, _) in faults.items():
                path = folder / "A" / (project + ".py")
                code = path.read_text(encoding="utf8")
                path.write_text(code + f"""
original = solve
def solve(x):
    return {value} if {condition} else original(x)
""", encoding="utf8")
            results = evaluate.replay(folder)
            for project, (_, _, label) in faults.items():
                self.assertGreater(results["projects"][project]["A"]["counts"][label], 0)
