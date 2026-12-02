# 03: Supply Audit

Volunteers logged incoming supplies in a CSV file. Today's audit stops at the
first invalid quantity and treats `Lanyard` and `lanyard` as different items.
Produce a useful report even when some records are incomplete.

## Your task

Update `audit_supplies(source)` in `supply_audit.py`. It receives a text stream
with the header `item,quantity` and returns `totals` and `rejected_rows`.

- Trim the item name and convert it to lowercase. A missing or blank name is invalid.
- Trim the quantity. It must contain only ASCII digits and represent a value
  greater than zero. A missing quantity is invalid.
- Sum valid quantities by normalized item. Skip invalid records, and return
  their record numbers in input order. Count the header as record 1.

For [deliveries.csv](deliveries.csv), the expected result is:

```python
{
    "totals": {"lanyard": 12, "wristband": 6, "badge": 2},
    "rejected_rows": [4, 6, 7, 8],
}
```

## Run locally

From this lab's directory, run:

```sh
python -m unittest discover -v
```

**Copilot prompt:** "Explain how `csv.DictReader` represents a missing cell
versus an empty one. How can we report a bad row without stopping the audit?"
