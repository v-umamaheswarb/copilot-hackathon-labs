# 03: Supply Audit | What didn't make the truck?

## Background

The last supply truck leaves in ten minutes. The receiving desk has a CSV
of deliveries, including a half-entered badge count. The buyer needs two
different answers: which entries should a volunteer check, and which items
are short **based on the stock we can actually count**?

## Objective

Repair the intake step in [supply_audit.py](supply_audit.py). Then reconcile
accepted quantities against the packing plan without losing the audit trail.

## Specifications

1. `audit_supplies(source)` reads a text stream with header `item,quantity`.
   Trim names and lowercase them. Trim quantities and accept only ASCII digits
   representing a positive integer. Reject missing or blank fields, zero,
   signs, fractions and non-ASCII digits.
2. Sum valid records by normalized name. Skip each invalid record but record
   its number once, in input order. Number CSV records, not physical lines;
   the header is record 1.
3. `stock_variance(totals, plan)` returns **received minus planned** for every
   item with a difference. Count absent keys as zero on either side. Omit
   matches: a negative count means "load more"; a positive count means surplus.

### Example: make the truck call

[deliveries.csv](deliveries.csv) is the runnable input. It includes lanyard
deliveries of 4 and 8, a decimal wristband count, and a badge row missing a
cell. The plan calls for 12 lanyards, 5 badges and 4 pens.

```sh
python -c "from supply_audit import audit_supplies, stock_variance; from pathlib import Path; from io import StringIO; a = audit_supplies(StringIO(Path('deliveries.csv').read_text(encoding='utf-8'))); print(a); print(stock_variance(a['totals'], {'lanyard': 12, 'badge': 5, 'pen': 4}))"
```

Expected values (dictionary order doesn't matter):

```text
{'totals': {'lanyard': 12, 'wristband': 6, 'badge': 2}, 'rejected_rows': [4, 6, 7, 8]}
{'badge': -3, 'pen': -4, 'wristband': 6}
```

## Getting started

[Fork and clone, or open your fork in Codespaces](../../README.md#fork-and-run).
From the repository root (`py -3` also works on Windows):

```sh
cd challenges
cd 03-supply-audit
python -m unittest discover -v
```

## Work through it

1. Number the fixture's records on paper. **Ask Copilot:** "What does
   `csv.DictReader` give me for `Badge` versus `Badge,`? Why does converting
   to `int` alone accept too much?"
2. Make [the intake tests](test_supply_audit.py) pass before tackling the plan.
   Keep malformed-record handling separate from the stock comparison.
3. Trace an item found only in the plan and one found only on the truck.
   **Ask Copilot:** "Give me a case where iterating only the deliveries hides
   a shortage. What observation would catch the wrong subtraction order?"

**Constraints:** The header is supplied; plan keys are already normalized and
planned quantities are nonnegative integers. Don't edit the CSV or either
input dictionary to make the comparison work.

**Done when:** Tests pass and you can use the two reports to name what the
truck should load, and separately which records a volunteer should revisit.

**Stretch:** Produce a pickup slip containing only shortages, largest shortage
first, with alphabetical item names breaking ties.
