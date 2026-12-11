"""Unit tests for the password evaluation logic."""

import unittest

from password_checker import StrengthLevel, evaluate_password


class PasswordEvaluationTestCase(unittest.TestCase):
    """Tests for overall strength classification and suggestions."""

    def test_no_rules_passed_yields_weak(self):
        # Seven spaces: shorter than 8, no upper/lower/digit/special.
        result = evaluate_password("       ")
        self.assertEqual(result.strength, StrengthLevel.WEAK)
        self.assertEqual(result.passed_count, 0)
        self.assertEqual(result.failed_count, 5)
        self.assertTrue(len(result.suggestions) > 0)

    def test_some_rules_passed_yields_medium(self):
        # "Password": length, uppercase and lowercase pass -> 3 of 5 -> Medium.
        result = evaluate_password("Password")
        self.assertEqual(result.strength, StrengthLevel.MEDIUM)
        self.assertEqual(result.passed_count, 3)
        self.assertEqual(result.failed_count, 2)

    def test_all_basic_rules_passed_yields_strong(self):
        result = evaluate_password("Password1!")
        self.assertEqual(result.strength, StrengthLevel.STRONG)
        self.assertEqual(result.passed_count, 5)
        self.assertEqual(result.failed_count, 0)
        self.assertEqual(result.suggestions, ())

    def test_weak_result_for_low_complexity_password(self):
        result = evaluate_password("password")
        self.assertEqual(result.strength, StrengthLevel.WEAK)
        self.assertEqual(result.passed_count, 2)

    def test_suggestions_are_generated_for_failed_rules(self):
        result = evaluate_password("Password1")
        self.assertEqual(result.strength, StrengthLevel.MEDIUM)
        self.assertIn(
            "special",
            " ".join(result.suggestions).lower(),
        )

    def test_result_counts_are_consistent(self):
        result = evaluate_password("Password1!")
        self.assertEqual(result.passed_count + result.failed_count, len(result.checks))


if __name__ == "__main__":
    unittest.main()
