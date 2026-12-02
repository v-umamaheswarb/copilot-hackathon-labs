import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


LAB = Path(__file__).resolve().parent


def run_cli(input_path: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(LAB / "feedback.py"), str(input_path), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class FeedbackTests(unittest.TestCase):
    def test_threshold_applies_to_the_selected_audience_only(self):
        result = run_cli(LAB / "feedback.json", "--audience", "first-time", "--min-responses", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [
            {"session": "Lightning Talks", "responses": 2, "positive": 1},
        ])

    def test_filter_cannot_hide_an_invalid_audience(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "ratings.json"
            source.write_text('[{"session":"Lab","rating":4,"audience":"visitor"}]', encoding="utf-8")
            result = run_cli(source, "--audience", "returning")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("audience", result.stderr.lower())
        self.assertNotIn("Traceback", result.stderr)

    def test_report_groups_names_counts_positive_responses_and_sorts(self):
        result = run_cli(LAB / "feedback.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            json.loads(result.stdout),
            [
                {"session": "Intro to Prototyping", "responses": 1, "positive": 0},
                {"session": "Lightning Talks", "responses": 2, "positive": 1},
                {"session": "Prototype Studio", "responses": 3, "positive": 2},
            ],
        )

    def test_minimum_response_count_is_inclusive(self):
        result = run_cli(LAB / "feedback.json", "--min-responses", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            [entry["session"] for entry in json.loads(result.stdout)],
            ["Lightning Talks", "Prototype Studio"],
        )

    def test_invalid_rating_is_rejected_without_a_partial_report(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "ratings.json"
            source.write_text(
                json.dumps(
                    [
                        {"session": "Good record", "rating": 5},
                        {"session": "Bad record", "rating": True},
                    ]
                ),
                encoding="utf-8",
            )
            result = run_cli(source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("rating", result.stderr.lower())
        self.assertNotIn("Traceback", result.stderr)

    def test_invalid_json_has_a_cli_error(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "malformed.json"
            source.write_text("[", encoding="utf-8")
            result = run_cli(source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("feedback", result.stderr.lower())
        self.assertNotIn("Traceback", result.stderr)
