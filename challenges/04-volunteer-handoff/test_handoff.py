import unittest

from handoff import Station, render_board, render_digest


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.stations = [
            Station("Welcome", 2, 2, True),
            Station("Workshop", 1, 2, False),
            Station("Info", 3, 2, False),
        ]

    def test_board_keeps_order_and_plain_text_format(self):
        self.assertEqual(
            render_board(self.stations),
            "Welcome: ready\nWorkshop: needs volunteers\nInfo: needs supplies",
        )

    def test_digest_keeps_order_and_pair_format(self):
        self.assertEqual(
            render_digest(self.stations),
            [
                ("Welcome", "ready"),
                ("Workshop", "needs volunteers"),
                ("Info", "needs supplies"),
            ],
        )

    def test_empty_handoff_has_no_placeholder_entries(self):
        self.assertEqual(render_board([]), "")
        self.assertEqual(render_digest([]), [])
