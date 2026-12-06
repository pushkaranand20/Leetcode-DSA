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


    def test_solved_questions_uses_graphql_progress_query(self):
        client = sync.LeetCodeClient.__new__(sync.LeetCodeClient)
        calls = []
        def fake_graphql(query, variables):
            calls.append(variables)
            return {"userProgressQuestionList": {
                "totalNum": 1,
                "questions": [{"title": "Two Sum", "titleSlug": "two-sum"}],
            }}
        client.graphql = fake_graphql
        result = client.solved_questions()
        self.assertEqual(result[0]["titleSlug"], "two-sum")
        self.assertEqual(calls[0]["filters"]["questionStatus"], "SOLVED")

    def test_submissions_for_question_paginates_graphql_history(self):
        client = sync.LeetCodeClient.__new__(sync.LeetCodeClient)
        calls = []
        def fake_graphql(query, variables):
            calls.append(variables)
            if len(calls) == 1:
                return {"questionSubmissionList": {
                    "lastKey": "cursor-1", "hasNext": True,
                    "submissions": [{"id": 101, "statusDisplay": "Accepted"}],
                }}
            return {"questionSubmissionList": {
                "lastKey": "cursor-1", "hasNext": False,
                "submissions": [{"id": 102, "statusDisplay": "Accepted"}],
            }}
        client.graphql = fake_graphql
        result = client.submissions_for_question("two-sum")
        self.assertEqual([item["id"] for item in result], [101, 102])
        self.assertEqual(calls[1]["lastKey"], "cursor-1")
        self.assertEqual(calls[1]["questionSlug"], "two-sum")


if __name__ == "__main__":
    unittest.main()
