import json
from pathlib import Path
import unittest

import recurrence as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_same_day(self):
        r = model.analyze(self.sample)
        self.assertEqual(r[0]["days"],2)
        self.assertEqual(r[0]["peak_mw"],30)
        self.assertFalse(r[1]["repeat"])

    def test_cutoff(self):
        self.sample["min_confidence"] = 100
        self.assertEqual(model.analyze(self.sample),[])


if __name__ == "__main__":
    unittest.main()
