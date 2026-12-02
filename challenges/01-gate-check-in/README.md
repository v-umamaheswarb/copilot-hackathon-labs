# 01: Gate Check-in

The festival's badge scanner sometimes sends the same event twice. It can also
add whitespace or change letter case. The headcount must represent people, not
scanner events.

## Your task

Fix `summarize_scans(scans, roster)` in `check_in.py`. The roster contains
canonical badge IDs. Trim whitespace and uppercase each scan before looking it
up. Classify each scan into exactly one counter:

- `admitted`: the first scan for a known badge.
- `duplicate`: any later scan for that same known badge, within the current batch.
- `unknown`: any scan that isn't on the roster, including blanks and repeated unknown IDs.

For a roster with `A01` and scans `[" a01 ", "A01", "X99"]`, the result is
`{"admitted": 1, "duplicate": 1, "unknown": 1}`.

## Run locally

From this lab's directory, run:

```sh
python -m unittest discover -v
```

One baseline case passes. The retry case should pass after your fix.

**Copilot prompt:** "Trace the retry test by hand. Which scan should change
which counter, and where does the starter disagree?"
