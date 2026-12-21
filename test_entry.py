import re
import unittest

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_length_gate(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 1000)
        self.assertTrue(ENTRY.strip())

    def test_all_public_notes_present(self):
        text = ENTRY.lower()
        for note in (
            "black coffee",
            "vanilla",
            "jasmine",
            "orange blossom",
            "pear",
            "pink pepper",
            "patchouli",
            "cedarwood",
        ):
            self.assertIn(note, text)

    def test_grams_sum_to_batch(self):
        grams = [float(g) for g in re.findall(r"^(\d+\.\d+) g ", ENTRY, re.M)]
        self.assertEqual(len(grams), 9)
        self.assertAlmostEqual(sum(grams), 30.0, places=6)
        self.assertAlmostEqual(sum(grams[1:]), 6.0, places=6)

    def test_method_maceration_and_safety(self):
        text = ENTRY.lower()
        for phrase in ("method:", "macerate 2 weeks", "cure 1 more week",
                       "patch-test", "24 hours", "flammable"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
