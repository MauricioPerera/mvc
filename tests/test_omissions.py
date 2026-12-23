import json
import unittest

from benchmark.omissions import score


class OmissionBenchmark(unittest.TestCase):
    def test_replay(self):
        expected = json.loads((score.ROOT / "results.json").read_text())
        self.assertEqual(score.replay(), expected)
        self.assertEqual(score.transcript(), (score.ROOT / "interview.md").read_text(encoding="utf8"))

    def test_blind_packet(self):
        rules = score.load_rules((score.ROOT / "rules.txt").read_text(encoding="utf8"))
        questions, topics, packet = score.batch(score.ROOT, rules)
        self.assertEqual(len(questions), 30)
        for case, ids in topics.items():
            self.assertEqual(sorted(ids), list(range(10)))
            for topic, answer in rules[case]:
                self.assertIn(topic, packet)
                self.assertNotIn(answer, packet)

    def test_budget(self):
        results = score.replay()
        for judge in ("primary", "secondary"):
            for arm in score.ARMS:
                for row in results[judge][arm]["cases"].values():
                    self.assertEqual(len(row["ids"]), 5)
                    self.assertEqual(row["coverage"], len(set(row["ids"]) - {0}))
                    self.assertEqual(row["critical"], len(set(row["ids"]) & {1, 2, 3, 4}))
