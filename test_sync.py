import unittest

import sync_leetcode as sync


class SyncHelpersTest(unittest.TestCase):
    def test_clean_removes_html_and_normalizes_whitespace(self):
        self.assertEqual(
            sync.clean("<p>Find <b>two</b> values</p>\n<p>quickly</p>"),
            "Find two values quickly",
        )

    def test_slug_normalizes_problem_title(self):
        self.assertEqual(sync.slug("Container With Most Water!"), "container-with-most-water")

    def test_fallback_uses_review_when_no_signal_exists(self):
        result = sync.rule_based_classify(
            "Unusual Puzzle", "A novel constraint problem.", "def solve(): return 42", []
        )
        self.assertEqual(result["primary_pattern"], "Needs-Review")
        self.assertLess(result["confidence"], 0.55)

    def test_fallback_detects_clear_pattern_hint(self):
        result = sync.rule_based_classify(
            "Container With Most Water",
            "Find maximum area between two vertical lines.",
            "left = 0; right = len(height) - 1",
            [],
        )
        self.assertEqual(result["primary_pattern"], "Two-Pointers")

    def test_solution_index_groups_metadata_by_primary_pattern(self):
        metadata = {
            "123": {
                "title": "Two Sum",
                "problem_url": "https://leetcode.com/problems/two-sum/",
                "difficulty": "Easy",
                "language": "java",
                "path": "solutions/Arrays-and-Hashing/two-sum/submission-123.java",
                "primary_pattern": "Arrays-and-Hashing",
                "confidence": 0.9,
            }
        }
        rendered = sync.render_solution_index(metadata)
        self.assertIn("## Arrays and Hashing", rendered)
        self.assertIn("[Two Sum]", rendered)
        self.assertIn("Tracked accepted submissions: **1**", rendered)


if __name__ == "__main__":
    unittest.main()
