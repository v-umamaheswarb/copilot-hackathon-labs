# GitHub Copilot Hackathon: Community Event Ops

Your team is running a community tech festival. Build and improve the small tools
that keep check-in, workshops, supplies, volunteer handoffs, and feedback moving.
Each lab is self-contained, so you can start anywhere.

## Fork and run

You'll need [Git](https://git-scm.com/downloads), [Python 3.11 or newer](https://www.python.org/downloads/),
and [GitHub Copilot in your editor](https://docs.github.com/en/copilot/get-started/quickstart)
for the suggested prompts. The code and tests use only the Python standard
library. No package install, API keys, or live event data are needed.

1. Click **Fork** at the top of this repository, then create the fork under your account.
2. In your fork, choose **Code > Codespaces > Create codespace** and open the
   terminal, or replace `YOUR-USERNAME` below and clone your fork locally:

   ```sh
   git clone https://github.com/YOUR-USERNAME/copilot-hackathon-labs.git
   cd copilot-hackathon-labs
   ```

3. From the repository root, pick a lab below and run its getting-started commands.
   If `python` is unavailable, use `python3` on macOS/Linux or `py -3` on Windows
   in the same commands.

For example, from the repository root:

```sh
cd challenges
cd 01-gate-check-in
python -m unittest discover -v
```

Run discovery **inside the chosen lab**: zero tests is not a successful lab
run. The starter outcomes below are intentional. In lab 03 the decimal input
raises `ValueError` and the unfinished plan comparison raises `NotImplementedError`.
If Python cannot start or import the lab module, check the interpreter and
current directory first. The examples in each brief show the **finished**
behavior; make the tests pass by changing the starter, not the expectations.

## Choose a challenge

| Challenge brief | First milestone → final decision | Untouched starter |
| --- | --- | --- |
| [01: Gate Check-in](challenges/01-gate-check-in/README.md) | Classify badge retries, then attribute admissions across gate uploads | 1 pass, 2 failures |
| [02: Workshop Waitlist](challenges/02-workshop-waitlist/README.md) | Rank unique signups, then refill benches after withdrawals | 1 pass, 4 failures |
| [03: Supply Audit](challenges/03-supply-audit/README.md) | Salvage valid CSV records, then flag shortages and surplus against plan | 1 pass, 1 failure, 2 errors |
| [04: Volunteer Handoff](challenges/04-volunteer-handoff/README.md) | Unify two renderers' readiness rules, then account for pending pickups | 3 pass, 1 failure |
| [05: Feedback Brief](challenges/05-feedback-brief/README.md) | Produce a validated JSON report, then compare the festival and audience views | 1 pass, 5 failures |

Use Copilot to explain one surprising result or suggest an edge case. Review its
suggestions, run the checks, and be ready to explain what you kept or changed.
For your demo, show one check or sample run and share the commit from your fork.
