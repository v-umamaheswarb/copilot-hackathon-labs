import argparse
import json
from collections import Counter
from pathlib import Path


def summarize_feedback(
    responses: list[dict[str, str | int]], min_responses: int, audience: str | None = None
) -> list[dict[str, str | int]]:
    counts = Counter(response["session"] for response in responses)
    return [{"session": name, "responses": count} for name, count in counts.items()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize workshop feedback.")
    parser.add_argument("input", type=Path, help="Path to a JSON feedback file")
    parser.add_argument("--min-responses", type=int, default=1)
    parser.add_argument("--audience", choices=("first-time", "returning"))
    args = parser.parse_args()
    if args.min_responses < 1:
        parser.error("--min-responses must be positive")

    try:
        with args.input.open(encoding="utf-8") as source:
            responses = json.load(source)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.error(f"Cannot read feedback: {error}")

    try:
        report = summarize_feedback(responses, args.min_responses, args.audience)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
