# GitHub Copilot Hackathon: Community Event Ops

Your team is running a community tech festival. Build and improve the small tools
that keep check-in, workshops, supplies, volunteer handoffs, and feedback moving.
Each lab is self-contained, so you can start anywhere.

## Fork and run locally

You'll need [Git](https://git-scm.com/downloads), [Python 3.11 or newer](https://www.python.org/downloads/),
and [GitHub Copilot in your editor](https://docs.github.com/en/copilot/get-started/quickstart)
for the suggested prompts. The code and tests use only the Python standard
library. No package install, API keys, or live event data are needed.

1. Click **Fork** at the top of this repository, then create the fork under your account.
2. Replace `YOUR-USERNAME` with your GitHub username, then clone your fork:

   ```sh
   git clone https://github.com/YOUR-USERNAME/copilot-hackathon-labs.git
   cd copilot-hackathon-labs
   ```

3. Open the clone in your editor. Pick a lab and run the command in its README.
   If `python` is unavailable, use `python3` on macOS/Linux or `py -3` on Windows
   in the same commands.

For example, from the repository root:

```sh
cd challenges
cd 01-gate-check-in
python -m unittest discover -v
```

In labs 01, 02, 03, and 05, some tests **intentionally fail** in the starter.
Make the checks pass by changing the implementation, not by weakening the tests.
Lab 04 starts green: keep its checks passing while you remove duplicated logic.

## Choose a challenge

| Lab | What you'll do | Difficulty |
| --- | --- | --- |
| [01: Gate Check-in](challenges/01-gate-check-in/README.md) | Diagnose duplicate badge scans and fix the counters | Beginner |
| [02: Workshop Waitlist](challenges/02-workshop-waitlist/README.md) | Allocate seats by priority without losing signup order | Beginner |
| [03: Supply Audit](challenges/03-supply-audit/README.md) | Reconcile messy CSV input and report rejected records | Intermediate |
| [04: Volunteer Handoff](challenges/04-volunteer-handoff/README.md) | Refactor a shared rule without changing two output formats | Intermediate |
| [05: Feedback Brief](challenges/05-feedback-brief/README.md) | Build a command-line report with predictable output and helpful errors | Intermediate |

Use Copilot to explain one surprising result or suggest an edge case. Review its
suggestions, run the checks, and be ready to explain what you kept or changed.
For your demo, show one check or sample run and share the commit from your fork.
