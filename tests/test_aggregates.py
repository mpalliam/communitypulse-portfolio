"""Check the public-safe aggregate artifact contract without loading contributor data."""
import json
import unittest
from pathlib import Path

REPORTS = Path(__file__).resolve().parent.parent / "reports"


def load(name):
    return json.loads((REPORTS / name).read_text())


class AggregateTest(unittest.TestCase):
    def test_monthly_counts_reconcile(self):
        report = load("pipeline_report.json")
        months = load("activity_monthly.json")["months"]
        self.assertEqual(len(months), 48)
        self.assertEqual(len({row["month"] for row in months}), 48)
        for field in ("posts", "comments"):
            self.assertEqual(sum(row[field] for row in months), report["tables"][field]["rows"])
        expected = {"month", "posts", "comments", "replies_to_others",
                    "contributors", "helpers", "new_contributors"}
        for row in months:
            self.assertEqual(set(row), expected)
            self.assertLessEqual(row["helpers"], row["contributors"])
            self.assertLessEqual(row["new_contributors"], row["contributors"])

    def test_no_identity_or_raw_text_fields(self):
        banned = {"author", "username", "user_id", "author_id", "post_id",
                  "comment_id", "body", "raw_text", "email"}
        def visit(obj):
            if isinstance(obj, dict):
                self.assertFalse(banned & {str(k).lower() for k in obj})
                for value in obj.values():
                    visit(value)
            elif isinstance(obj, list):
                for value in obj:
                    visit(value)
        for path in REPORTS.glob("*.json"):
            with self.subTest(report=path.name):
                visit(json.loads(path.read_text()))

    def test_split_and_final_score(self):
        pipeline = load("pipeline_report.json")
        final = load("final_test_summary.json")
        self.assertEqual(sum(r["rows"] for r in pipeline["labels"]["by_split"]), 52154)
        test_rows = next(r["rows"] for r in pipeline["labels"]["by_split"] if r["split"] == "test")
        self.assertEqual(final["test_rows"], test_rows)
        self.assertEqual(final["baseline"]["boosting"]["pr_auc"], 0.793)
        self.assertIsNone(load("part2_baseline.json")["test"])
        self.assertLess(final["network_comparison"]["boosting"]["ci"][0], 0)
        self.assertGreater(final["network_comparison"]["boosting"]["ci"][1], 0)


if __name__ == "__main__":
    unittest.main()
