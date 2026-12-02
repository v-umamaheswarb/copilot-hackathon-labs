# 02: Workshop Waitlist

The starter confirms seats in arrival order. Before registrations open, the
event team needs it to honor priority signups and ignore duplicate submissions.

## Your task

Update `allocate_seats(signups, capacity)` in `waitlist.py`.

1. Keep only the first signup for each attendee ID, including its priority flag.
2. Put priority signups before regular signups. Preserve arrival order within
   each group, and don't change the input list.
3. Return `{"confirmed": [...], "waitlisted": [...]}` using attendee IDs in
   that order. Fill up to `capacity` seats. At zero capacity, waitlist everyone.
   Raise `ValueError` for a negative capacity.

For `lee` (regular), `maya` (priority), and `robin` (regular), one seat means
`maya` is confirmed and `lee`, then `robin`, are waitlisted.

## Run locally

From this lab's directory, run:

```sh
python -m unittest discover -v
```

**Copilot prompt:** "Propose two ways to preserve order while grouping signups.
Show how each handles a duplicate who changes their priority flag."
