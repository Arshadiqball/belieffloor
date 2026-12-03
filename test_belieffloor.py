import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import belieffloor as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            result = gate.ship(folder, "lease", "March", 0.9, "2026-06-01", "file", 0.8)
            self.assertTrue(result["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            result = gate.ship(folder, "lease", "March", 0.2, "2026-06-01", "file", 0.8)
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
