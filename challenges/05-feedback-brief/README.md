# 05: Feedback Brief | Whose ratings made the report?

## Background

The program chair is deciding which sessions to repeat. The overall ratings
look promising, but the welcome team wants the view from **first-time
attendees**. One older form didn't ask about audience. It should count toward
the festival brief, not be silently assigned to either group.

## Objective

Finish the JSON reporting CLI in [feedback.py](feedback.py). Use the same
report format for the full festival and for one selected audience, so the
chair can compare them without changing the spreadsheet importer.

## Specifications

1. Read a JSON array of records. Each needs a nonblank string `session` and an
   integer `rating` from 1 to 5 inclusive (not a JSON boolean). If `audience`
   is present, it must be exactly `"first-time"` or `"returning"`; missing is valid.
2. With no `--audience`, include all records. With `--audience first-time` or
   `--audience returning`, count only that group. Validate the **entire file**
   even when a filter would exclude the bad record.
3. Group by trimmed, case-sensitive session name. Count responses and count
   ratings of 4 or 5 as `positive`. Keep groups at or above `--min-responses`
   **after filtering**; the default is 1 and the argument must be a positive integer.
4. On success, write a JSON array to stdout in ascending Python string order
   by session, with exactly `session`, `responses`, `positive` per entry.
   No groups means `[]`. On failure, exit nonzero, leave stdout empty, and
   explain the problem on stderr without a traceback. Identify invalid fields.

### Example: two briefs from one file

[feedback.json](feedback.json) contains six ratings. Lightning Talks has two
first-time ratings (4 and 2); Prototype Studio has three ratings but only one
from a first-time attendee. Run both commands from the lab directory:

```sh
python feedback.py feedback.json --min-responses 2
python feedback.py feedback.json --min-responses 2 --audience first-time
```

Expected JSON for the festival:

```json
[
  {"session": "Lightning Talks", "responses": 2, "positive": 1},
  {"session": "Prototype Studio", "responses": 3, "positive": 2}
]
```

Expected JSON for the welcome team:

```json
[
  {"session": "Lightning Talks", "responses": 2, "positive": 1}
]
```

## Getting started

[Fork and clone, or open your fork in Codespaces](../../README.md#fork-and-run).
From the repository root (`py -3` also works on Windows):

```sh
cd challenges
cd 05-feedback-brief
python -m unittest discover -v
```

## Work through it

1. Run the unfiltered command. **Ask Copilot:** "Trace the record with spaces
   around its session name. Which output row should it contribute to?"
2. Build the aggregate report before adding the audience filter. Use
   [test_feedback.py](test_feedback.py) to check the CLI from outside the
   process, including its exit code.
3. Change one rating to `true` in a **copy** of the fixture. **Ask Copilot:**
   "Which part of my validation distinguishes a boolean from an integer?
   Could selecting another audience hide this error?"

**Constraints:** Keep JSON on stdout machine-readable; indentation doesn't
matter. No spreadsheet library, network request, or API key is needed.

**Done when:** Tests pass, both commands produce the expected arrays, and
you can explain why Prototype Studio disappears rather than reporting one response.

**Stretch:** Add a separate comparison view that shows the positive percentage
for each audience side by side. Distinguish "no responses" from "zero positive."
