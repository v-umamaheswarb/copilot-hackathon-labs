# 05: Feedback Brief

The event team has a JSON file of attendee ratings. The starter CLI counts
responses, but the team needs a report that a spreadsheet import can consume.

## Your task

Complete `feedback.py`.

- Accept a JSON array of records with a nonblank string `session` and an integer
  `rating` from 1 through 5. JSON booleans are not ratings.
- Group by trimmed, case-sensitive session name. Emit a JSON array sorted by
  session name in ascending Python string order, with exactly `session`,
  `responses`, and `positive` per entry. A positive response is a 4 or 5.
- Keep sessions with at least `--min-responses N` valid responses (default 1).
  `N` must be a positive integer.
- Reject invalid input instead of emitting a partial report. Print a useful
  error to standard error without a traceback, and exit nonzero. For invalid
  records, identify the field that failed validation.

## Run locally

From this lab's directory, run:

```sh
python -m unittest discover -v
python feedback.py feedback.json --min-responses 2
```

The completed command should produce this JSON (whitespace doesn't matter):

```json
[
  {"session": "Lightning Talks", "responses": 2, "positive": 1},
  {"session": "Prototype Studio", "responses": 3, "positive": 2}
]
```

**Copilot prompt:** "Review the CLI's happy path and invalid-input paths.
What should go to standard output versus standard error, and how can we check
that without inspecting the implementation?"
