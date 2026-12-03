import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import beliefstore

class BeliefStoreTests(unittest.TestCase):
    def test_use_returns_confidence_and_date(self):
        db = {}
        beliefstore.remember(db, "port", "443", 0.75, "2026-12-02", "notes.md")
        used = beliefstore.use(db, "port")
        self.assertEqual(used["confidence"], 0.75)
        self.assertEqual(used["confirmed_at"], "2026-12-02")

    def test_confidence_bounds(self):
        with self.assertRaises(ValueError):
            beliefstore.remember({}, "k", "v", 1.1, "2026-01-01", "s")
        with self.assertRaises(ValueError):
            beliefstore.remember({}, "k", "v", -0.1, "2026-01-01", "s")

    def test_bad_date_rejected(self):
        with self.assertRaises(ValueError):
            beliefstore.remember({}, "k", "v", 0.5, "2026/01/01", "s")

    def test_missing_key_raises(self):
        with self.assertRaises(KeyError):
            beliefstore.use({}, "missing")

if __name__ == "__main__":
    unittest.main()
