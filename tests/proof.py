"""Regression checks for proof.py. Run from the repository with Python 3 and Pillow."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SKILL = Path(__file__).resolve().parents[1] / "skills/aura"
SOURCE = SKILL / "references/lamp-preview.png"


class ProofTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.changed = Path(folder.name) / "one edit.png"
        self.output = Path(folder.name) / "compare two.png"
        with Image.open(SOURCE) as src:
            im = src.convert("RGBA")
            im.putpixel((21, 14), (250, 30, 0, 255))
            im.save(self.changed)

    def run_proof(self, code, *args):
        result = subprocess.run([sys.executable, SKILL / "scripts/proof.py", SOURCE, self.changed,
                                 "-o", self.output, "--diff", *map(str, args)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr)
        if code == 2:
            self.assertIn("error:", result.stderr)
            return
        with Image.open(self.output) as proof:
            proof.verify()
        return json.loads(result.stdout)

    def test_inside_and_outside(self):
        data = self.run_proof(1, "--fixed", 0, 0, 21, 15, "--fixed", 20, 14, 2, 1)
        self.assertFalse(data["fixed_regions_pass"])
        left, right = data["fixed_regions"]
        self.assertIsNone(left["bounds_ltrb_exclusive"])
        self.assertEqual(right["bounds_ltrb_exclusive"], [21, 14, 22, 15])
        old = self.output.read_bytes()
        self.run_proof(2)
        self.assertEqual(self.output.read_bytes(), old)

    def test_unchanged(self):
        data = self.run_proof(0, "--fixed", 22, 0, 10, 40)
        self.assertTrue(data["fixed_regions_pass"])
        self.assertEqual(data["pixels_above_threshold"], 1)

    def test_origin(self):
        data = self.run_proof(0, "--crop", 20, 10, 8, 8)
        self.assertEqual(data["bounds_ltrb_exclusive"], [21, 14, 22, 15])

    def test_reject(self):
        self.run_proof(2, "--fixed", -1, 0, 2, 2)
        self.run_proof(2, "--fixed", 0, 0, 1, 1, "--crop", 0, 0, 1, 1)
        self.run_proof(2, "--threshold", 256)
        self.run_proof(2, "--fixed", 1, 1, 999999, 999999)
        self.changed.unlink()
        self.run_proof(2)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
