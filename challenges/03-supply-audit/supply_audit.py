import csv
from typing import TextIO, TypedDict


class Audit(TypedDict):
    totals: dict[str, int]
    rejected_rows: list[int]


def audit_supplies(source: TextIO) -> Audit:
    totals: dict[str, int] = {}
    for row in csv.DictReader(source):
        item = row["item"]
        totals[item] = totals.get(item, 0) + int(row["quantity"])
    return {"totals": totals, "rejected_rows": []}


def stock_variance(totals: dict[str, int], plan: dict[str, int]) -> dict[str, int]:
    """Report nonzero differences: received minus planned."""
    raise NotImplementedError("Compare the audited totals with the packing plan")
