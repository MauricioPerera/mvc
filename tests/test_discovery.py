import json
import shutil
import tempfile
import unittest
from pathlib import Path

from benchmark.discovery import score


class DiscoveryTest(unittest.TestCase):
    def test_replay(self):
        rows = score.evaluate()
        self.assertEqual(rows, json.loads(score.read(score.ROOT / 'results.json')))
        for row in rows.values():
            self.assertEqual(row['cumulative'][-1], len(row['disclosed']))
            self.assertEqual(len(row['disclosed']) + len(row['missing']), 20)
            self.assertTrue(set(row['critical']) <= score.CRITICAL)

    def test_unrecorded_disclosure(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'trial'
            shutil.copytree(score.ROOT, copy)
            with (copy / 'A/a1.txt').open('a', encoding='utf8') as f:
                f.write('Extra decision\n')
            with self.assertRaisesRegex(ValueError, "Transcript mismatch"):
                score.evaluate(copy)
