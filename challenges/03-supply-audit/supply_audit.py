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
