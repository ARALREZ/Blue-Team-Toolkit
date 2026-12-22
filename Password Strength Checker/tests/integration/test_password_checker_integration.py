"""Integration tests for the complete password checking pipeline."""

import unittest

from password_checker import (
    STRENGTH_WEIGHTS,
    StrengthLevel,
    calculate_rule_coverage,
    evaluate_password,
)


class PasswordCheckerIntegrationTestCase(unittest.TestCase):
    """End-to-end checks across rules, evaluation and scoring."""

    def test_full_pipeline_for_strong_password(self):
        result = evaluate_password("Str0ng!Pass1")
        self.assertEqual(result.strength, StrengthLevel.STRONG)
        self.assertEqual(calculate_rule_coverage(result), 100)

    def test_full_pipeline_for_weak_password(self):
        result = evaluate_password("password")
        self.assertEqual(result.strength, StrengthLevel.WEAK)
        self.assertEqual(calculate_rule_coverage(result), 53)

    def test_all_rule_labels_have_weights(self):
        result = evaluate_password("Password1!")
        for check in result.checks:
            self.assertIn(check.label, STRENGTH_WEIGHTS)


if __name__ == "__main__":
    unittest.main()
