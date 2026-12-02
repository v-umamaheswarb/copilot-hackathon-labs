import unittest

from waitlist import Signup, allocate_seats


class WaitlistTests(unittest.TestCase):
    def test_withdrawals_remove_people_from_both_lists_before_refill(self):
        signups = [Signup("sol"), Signup("kim", True), Signup("val", True),
                   Signup("uma"), Signup("sol", True), Signup("teo")]
        self.assertEqual(
            allocate_seats(signups, 2, ("kim", "uma", "kim", "absent")),
            {"confirmed": ["val", "sol"], "waitlisted": ["teo"]},
        )

    def test_regular_signups_follow_arrival_order(self):
        signups = [Signup("lee"), Signup("robin")]
        self.assertEqual(
            allocate_seats(signups, 1),
            {"confirmed": ["lee"], "waitlisted": ["robin"]},
        )

    def test_priority_and_first_signup_win_without_reordering_input(self):
        signups = [
            Signup("lee"),
            Signup("maya", priority=True),
            Signup("lee", priority=True),
            Signup("jo", priority=True),
            Signup("robin"),
        ]
        before = signups.copy()
        self.assertEqual(
            allocate_seats(signups, 2),
            {"confirmed": ["maya", "jo"], "waitlisted": ["lee", "robin"]},
        )
        self.assertEqual(signups, before)

    def test_zero_capacity_still_uses_waitlist_order(self):
        signups = [Signup("lee"), Signup("maya", priority=True)]
        self.assertEqual(
            allocate_seats(signups, 0),
            {"confirmed": [], "waitlisted": ["maya", "lee"]},
        )

    def test_negative_capacity_is_rejected(self):
        with self.assertRaises(ValueError):
            allocate_seats([], -1)
