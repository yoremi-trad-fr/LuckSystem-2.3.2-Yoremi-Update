import tempfile
import unittest
from pathlib import Path

import mixed_patches as mp


class ExactPresetTest(unittest.TestCase):
    def setUp(self):
        self.data = b"abc\0abc\0\0\0\0\0"
        self.sections = [(".rdata", 0, len(self.data), 0x1000, len(self.data))]
        self.short = (0, b"abc", "A", "utf-8", "", "")
        self.long = (4, b"abc", "Longer", "utf-8", "", "")

    def test_exact_is_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp, "preset.py")
            for flag, exact in [("", False), ("EXACT_OFFSETS = True\n", True)]:
                p.write_text(flag + "PATCHES = []\n", encoding="utf-8")
                self.assertEqual(mp.load_preset(p), ([], exact))
            p.write_text("EXACT_OFFSETS = 1\nPATCHES = []\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                mp.load_preset(p)

    def test_two_fields_same_source(self):
        rows = mp.build_exact_rows(self.data, self.sections, [self.short, self.long])
        self.assertEqual([r["target"] for r in rows], ["A", "Longer"])
        self.assertEqual([r["rva"] for r in rows], [0x1000, 0x1004])

    def test_no_truncation_or_overlapping_fields(self):
        for entries in [[self.short, self.short], [(0, b"abc", "too long", "", "")],
                        [(0, b"bad", "bad", "", "")]]:
            with self.assertRaises(ValueError):
                mp.build_exact_rows(self.data, self.sections, entries)


if __name__ == "__main__":
    unittest.main()
