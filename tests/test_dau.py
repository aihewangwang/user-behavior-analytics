import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from clean import clean_events, read_csv
from analyze import compute_dau, compute_pv


class TestDAU(unittest.TestCase):
    def test_sample_expected(self):
        path = os.path.join(ROOT, "data", "sample_events.csv")
        rows = read_csv(path)
        cleaned, stats = clean_events(rows)
        dau = compute_dau(cleaned)
        pv = compute_pv(cleaned)

        self.assertEqual(dau.get("2026-10-12"), 2)
        self.assertEqual(dau.get("2026-10-13"), 3)
        self.assertEqual(pv.get("2026-10-12"), 3)
        self.assertEqual(pv.get("2026-10-13"), 3)
        self.assertEqual(stats["dup_event_id"], 1)
        self.assertEqual(stats["empty_id"], 1)
        self.assertEqual(stats["bad_time"], 1)
        self.assertEqual(stats["bad_type"], 1)
        self.assertEqual(stats["kept"], 6)


if __name__ == "__main__":
    unittest.main()