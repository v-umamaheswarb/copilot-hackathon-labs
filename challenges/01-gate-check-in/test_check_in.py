import unittest

from check_in import summarize_scans


class CheckInTests(unittest.TestCase):
    def test_exact_matches_and_unknown_badges(self):
        scans = ["A01", "X99", "B02"]
        self.assertEqual(
            summarize_scans(scans, {"A01", "B02"}),
            {"admitted": 2, "duplicate": 0, "unknown": 1},
        )

    def test_normalizes_before_counting_retries(self):
        scans = [" a01 ", "B02", "A01", "x99", " X99 ", "b02", " "]
        self.assertEqual(
            summarize_scans(scans, {"A01", "B02"}),
            {"admitted": 2, "duplicate": 2, "unknown": 3},
        )
