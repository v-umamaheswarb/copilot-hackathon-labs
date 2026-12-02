# 04: Volunteer Handoff | The station that can't open yet

## Background

At shift change, the wall board says the stage can open. It has two
volunteers and its own supplies, but its key packet is still at Stores,
where nobody is on duty. Volunteers read a text board; the shift coordinator
imports a list of pairs. Neither should have to guess what "ready" means.

## Objective

Refactor the duplicated decision in [handoff.py](handoff.py) without changing
either format. Then teach both views to report a pending pickup.

## Specifications

1. Establish local readiness first: understaffed means `needs volunteers`,
   even if supplies are missing. Otherwise missing supplies means
   `needs supplies`; otherwise the station is locally ready.
2. A station may name a dispatch desk in `pickup_from`. A locally ready
   station whose desk isn't ready reports `waiting for NAME`, using the
   desk's exact name. A ready desk clears the pickup. A station's own
   staffing or supply problem always takes precedence.
3. Use the full shift snapshot: the desk may appear later. `render_board`
   returns newline-separated `Name: status` lines (no trailing newline);
   `render_digest` returns `(name, status)` pairs. Both keep input order.
   For an empty shift return `""` and `[]`, respectively.

### Example: print both versions of the handoff

```sh
python -c "from handoff import Station as S, render_board, render_digest; shift = [S('Stage', 2, 2, True, 'Stores'), S('Help', 1, 1, True), S('Stores', 0, 1, False)]; print(render_board(shift)); print(render_digest(shift))"
```

```text
Stage: waiting for Stores
Help: ready
Stores: needs volunteers
[('Stage', 'waiting for Stores'), ('Help', 'ready'), ('Stores', 'needs volunteers')]
```

## Getting started

[Fork and clone, or open your fork in Codespaces](../../README.md#fork-and-run).
From the repository root (`py -3` also works on Windows):

```sh
cd challenges
cd 04-volunteer-handoff
python -m unittest discover -v
```

## Work through it

1. Read the original three format and ordering checks in
   [test_handoff.py](test_handoff.py). **Ask Copilot:** "Which lines are
   policy and which are just presentation? Where could a future edit drift?"
2. Refactor before adding the pickup rule. Keep those three checks green;
   the pickup test is deliberately red at this point.
3. Route pickup decisions through the same shared policy. **Ask Copilot:**
   "If I reverse the stations, which statuses should change, and which part
   of the rendered output must change?" Try it with the example.

**Constraints:** Names are unique, counts are nonnegative, every named desk
exists and desks have no pickup of their own. No graph traversal is required.
Leave the input list and existing four-argument station constructor usable.

**Done when:** Tests pass, there is one place to change status precedence,
and staffing Stores in the demo *and* marking its supplies ready clears Stage
in both views.

**Stretch:** Add a dispatcher view grouping waiting stations by desk so one
volunteer can make a single pickup round. Keep the two existing views intact.
