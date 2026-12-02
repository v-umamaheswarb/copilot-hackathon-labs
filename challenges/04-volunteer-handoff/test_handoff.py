import unittest

from handoff import Station, render_board, render_digest


class HandoffTests(unittest.TestCase):
    def test_pickup_status_uses_named_desk_even_if_listed_later(self):
        stations = [
            Station("Stage", 2, 2, True, "Stores"),
            Station("AV", 1, 1, False, "Stores"),
            Station("Info", 2, 1, True, "Print"),
            Station("Stores", 0, 1, False),
            Station("Print", 1, 1, True),
        ]
        expected = [("Stage", "waiting for Stores"), ("AV", "needs supplies"),
                    ("Info", "ready"), ("Stores", "needs volunteers"), ("Print", "ready")]
        self.assertEqual(render_digest(stations), expected)
        self.assertEqual(render_board(stations), "\n".join(f"{n}: {s}" for n, s in expected))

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
