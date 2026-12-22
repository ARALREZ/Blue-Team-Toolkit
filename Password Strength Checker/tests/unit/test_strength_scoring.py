"""Unit tests for the rule coverage scoring calculation."""

import unittest

from password_checker import (
    STRENGTH_WEIGHTS,
    StrengthLevel,
    StrengthResult,
    calculate_rule_coverage,
    evaluate_password,
)


class StrengthScoringTestCase(unittest.TestCase):
    """Tests for the weighted rule coverage percentage calculation."""

    def test_complete_rule_coverage_is_100_percent(self):
        result = evaluate_password("Password1!")
        self.assertEqual(calculate_rule_coverage(result), 100)

    def test_partial_rule_coverage_rounds_correctly(self):
        # "Password" passes length (30), uppercase (10) and lowercase (10):
        # score = 50 out of a total weight of 75 -> 66.67 -> 67.
        result = evaluate_password("Password")
        self.assertEqual(calculate_rule_coverage(result), 67)

    def test_zero_rule_coverage(self):
        # Seven spaces fail every rule.
        result = evaluate_password("       ")
        self.assertEqual(result.passed_count, 0)
        self.assertEqual(calculate_rule_coverage(result), 0)

    def test_total_weight_denominator(self):
        self.assertEqual(sum(STRENGTH_WEIGHTS.values()), 75.0)

    def test_empty_checks_do_not_divide_by_zero(self):
        result = StrengthResult(
            strength=StrengthLevel.WEAK,
            checks=(),
            passed_count=0,
            failed_count=0,
        )
        self.assertEqual(calculate_rule_coverage(result), 0)

    def test_coverage_is_clamped_to_zero_and_hundred(self):
        full_result = evaluate_password("Str0ng!Pass1")
        empty_result = evaluate_password("       ")
        self.assertEqual(calculate_rule_coverage(full_result), 100)
        self.assertEqual(calculate_rule_coverage(empty_result), 0)

    def test_common_password_keeps_full_coverage_but_gets_weak_final_result(self):
        # "Password1!" satisfies all basic rules (100% coverage) but is a
        # common password, so the final assessment is Weak.
        result = evaluate_password("Password1!")
        self.assertEqual(calculate_rule_coverage(result), 100)
        self.assertTrue(result.is_common)
        self.assertEqual(result.strength, StrengthLevel.WEAK)


if __name__ == "__main__":
    unittest.main()
