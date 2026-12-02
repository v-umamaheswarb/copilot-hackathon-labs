import unittest
from io import StringIO
from pathlib import Path

from supply_audit import audit_supplies


class SupplyAuditTests(unittest.TestCase):
    def test_clean_deliveries_are_combined(self):
        source = StringIO("item,quantity\nbadge,2\nbadge,3\n")
        self.assertEqual(
            audit_supplies(source),
            {"totals": {"badge": 5}, "rejected_rows": []},
        )

    def test_mixed_deliveries_keep_valid_rows_and_report_rejections(self):
        fixture = Path(__file__).with_name("deliveries.csv")
        with fixture.open(encoding="utf-8", newline="") as source:
            result = audit_supplies(source)
        self.assertEqual(
            result,
            {
                "totals": {"lanyard": 12, "wristband": 6, "badge": 2},
                "rejected_rows": [4, 6, 7, 8],
            },
        )

    def test_signed_and_non_ascii_quantities_are_rejected(self):
        source = StringIO("item,quantity\nbadge,+2\nlanyard,-1\npen,\u0663\n")
        self.assertEqual(
            audit_supplies(source),
            {"totals": {}, "rejected_rows": [2, 3, 4]},
        )
