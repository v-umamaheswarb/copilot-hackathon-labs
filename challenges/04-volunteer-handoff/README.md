# 04: Volunteer Handoff

The on-site board and the volunteer digest disagree whenever a rule change is
made to only one renderer. Both renderers work today, but they each decide
station readiness for themselves.

## Your task

Refactor `handoff.py` so that readiness is decided in **one place** and both
renderers reuse that decision. Keep the public functions, output formats, and
input order unchanged.

The current rule, in order:

1. If a station has fewer volunteers than it requires, it `needs volunteers`.
2. Otherwise, if its supplies aren't ready, it `needs supplies`.
3. Otherwise, it is `ready`.

In your demo, point to the one place a future rule would change and show how the
tests protect both renderers.

## Run locally

From this lab's directory, run:

```sh
python -m unittest discover -v
```

The tests should pass both before and after the refactor.

**Copilot prompt:** "Find the duplicated decision and describe the smallest
refactor. Which parts of these two functions should stay separate?"
