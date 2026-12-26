"""The two changes made to the copied iterate-pr script: Capy, and bold severity labels."""

import importlib.util
from pathlib import Path
import unittest

SCRIPT = (Path(__file__).resolve().parents[1]
          / ".agents/skills/iterate-pr/scripts/fetch_pr_feedback.py")
spec = importlib.util.spec_from_file_location("fetch_pr_feedback", SCRIPT)
feedback = importlib.util.module_from_spec(spec)
spec.loader.exec_module(feedback)


class FeedbackTests(unittest.TestCase):
    def test_bold_severity_labels(self):
        for body, level in (
            ("**High Severity**", "high"),
            ("**Medium Severity**", "medium"),
            ("**Low Severity**", "low"),
            ("**Critical Severity**", "high"),
            ("**mEdIuM sEvErItY**", "medium"),
            ("### Wrong condition\n\n**Medium Severity**\n\nThe details.", "medium"),
            ("This has **Medium Severity** in a sentence.", None),
            ("Medium Severity", None),
        ):
            with self.subTest(body=body):
                self.assertEqual(feedback.detect_logaf(body), level)

    def test_a_prefix_wins_over_a_bold_label(self):
        self.assertEqual(feedback.detect_logaf("h: fix this\n\n**Low Severity**"), "high")
        self.assertEqual(feedback.detect_logaf("l: a detail\n\n**High Severity**"), "low")

    def test_capy_is_a_review_bot(self):
        self.assertTrue(feedback.is_review_bot("capy-ai[bot]"))
        self.assertFalse(feedback.is_info_bot("capy-ai[bot]"))
        for body, level in (("Title\n\n**Medium Severity**", "medium"), ("Title\n\n**Critical Severity**", "high")):
            with self.subTest(body=body):
                self.assertEqual(feedback.categorize_comment({"user": {"login": "capy-ai[bot]"}}, body), level)
        self.assertEqual(feedback.categorize_comment({"user": {"login": "codecov[bot]"}}, "**High Severity**"), "bot")


if __name__ == "__main__":
    unittest.main()
