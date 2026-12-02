# 02: Workshop Waitlist | The last two soldering benches

## Background

The repair workshop has two benches left. Mentors have priority because they
pair with beginners, but everyone used the same signup form. Just before the
doors open, one mentor gives up a bench and a waitlisted guest withdraws.
The host needs one final door list, not a pile of confirmation emails.

## Objective

Turn the arrival-order allocator in [waitlist.py](waitlist.py) into a fair
queue, then refill vacated seats without making anyone sign up again.

## Specifications

1. Process `Signup` records in arrival order. Only the **first** submission
   for each case-sensitive attendee ID counts, including its priority flag.
2. Rank priority attendees before regular attendees. Within each group, keep
   arrival order. `allocate_seats(signups, capacity)` returns IDs in two lists:
   `confirmed` up to capacity, then everyone else in `waitlisted`.
3. The optional third argument, `cancelled`, is a tuple of IDs withdrawn at
   door-list freeze. Remove those people entirely, then fill every available
   seat from the surviving queue. Unknown and repeated withdrawals do nothing.
4. Zero benches means everyone still active is waitlisted. A negative capacity
   must raise `ValueError`, even if the list is empty.

### Example: reconstruct the final door list

```sh
python -c "from waitlist import Signup as S, allocate_seats; print(allocate_seats([S('sol'), S('kim', True), S('val', True), S('uma'), S('sol', True), S('teo')], 2, ('kim', 'uma', 'kim', 'absent')))"
```

```text
{'confirmed': ['val', 'sol'], 'waitlisted': ['teo']}
```

Before withdrawals, Kim and Val have benches. Sol's second form doesn't make
Sol a mentor; Sol moves up because Kim leaves and Sol was first in the regular queue.

## Getting started

[Fork and clone, or open your fork in Codespaces](../../README.md#fork-and-run).
From the repository root (`py -3` also works on Windows):

```sh
cd challenges
cd 02-workshop-waitlist
python -m unittest discover -v
```

## Work through it

1. Read [test_waitlist.py](test_waitlist.py). **Ask Copilot:** "Trace the
   starter with one seat and two submissions from the same person. Which
   information is lost before the slice?"
2. Make the two-argument allocator work first. Sketch the queue after
   deduplication, after grouping, and after withdrawals before changing code.
3. Run the example. **Ask Copilot:** "Design a test where alphabetizing tied
   attendees looks reasonable but promotes the wrong person."

**Constraints:** Do not mutate the input or change the two-argument return
format. IDs are nonblank strings; no identity lookup or packages are needed.

**Done when:** Tests pass, no ID appears twice or in both lists, and you can
show the door list before and after the same withdrawal batch.

**Stretch:** Compare the original and final lists in a separate function and
return only people who need a promotion notification, in seating order.
