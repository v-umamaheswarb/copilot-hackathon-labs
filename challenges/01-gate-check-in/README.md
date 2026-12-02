# 01: Gate Check-in | One badge, two entrances

## Background

At doors-open, the east gate loses its connection. Its tablet saves scans for
later. By the time the upload arrives, someone who used that entrance has also
scanned at the courtyard. The floor lead needs a headcount, but the technician
needs to know **which upload** contained the retries. A single total won't do.

## Objective

Fix the single-batch counter in [check_in.py](check_in.py), then produce a
breakdown by upload without admitting the same person twice.

## Specifications

1. `summarize_scans(scans, roster)` trims and uppercases each scan. The first
   match for a roster ID is `admitted`; each later match is `duplicate`.
   Count every nonmatch as `unknown`, even a blank or a repeated unknown ID.
2. `summarize_gates(batches, roster)` returns one counter dictionary per
   upload. The first upload containing a known badge gets the admission.
   An empty upload gets three zeros; no uploads means an empty list.
3. Use upload order, not an inferred time of entry. Remember admissions
   across uploads **within this call only**. Never remove IDs from the roster.

### Example: the courtyard upload arrives last

From the lab directory, run:

```sh
python -c "from check_in import summarize_gates; print(summarize_gates([[' p4 ', '?'], [], ['P4', 'S8', '?']], {'P4', 'S8'}))"
```

Expected result (dictionary key order doesn't matter):

```text
[{'admitted': 1, 'duplicate': 0, 'unknown': 1}, {'admitted': 0, 'duplicate': 0, 'unknown': 0}, {'admitted': 1, 'duplicate': 1, 'unknown': 1}]
```

Five scans, two people admitted. The last `?` is still unknown, not a retry.

## Getting started

[Fork and clone, or open your fork in Codespaces](../../README.md#fork-and-run).
From the repository root (on Windows, `py -3` can replace `python`):

```sh
cd challenges
cd 01-gate-check-in
python -m unittest discover -v
```

## Work through it

1. Trace the retry test in [test_check_in.py](test_check_in.py) before editing.
   **Ask Copilot:** "For each scan, show the raw input, lookup key and counter
   the starter actually increments."
2. Fix one upload first. Then decide which state belongs to the event and
   which belongs to an upload. Keep the two functions' classification rules consistent.
3. Run the tests and the example. **Ask Copilot:** "Suggest an input that
   distinguishes an unknown scan from a duplicate and exposes state leaking
   between two calls." Predict the output before running it.

**Constraints:** Inputs are in memory; roster entries are already canonical,
nonblank IDs. Use only the standard library. No database or clock is needed.

**Done when:** Tests pass, each upload's counters sum to its scan count, and
you can point to the upload that recorded the duplicate in the example.

**Stretch:** Add a separate report listing the canonical badges seen in more
than one upload. Repeated scans within just one upload should not qualify.
