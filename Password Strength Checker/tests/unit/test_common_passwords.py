"""Unit tests for the local common-password detection."""

import unittest

from password_checker import StrengthLevel, evaluate_password, is_common_password


class CommonPasswordTestCase(unittest.TestCase):
    """Tests for the built-in common-password list and detection."""

    def test_password_from_common_list_is_detected(self):
        self.assertTrue(is_common_password("password"))

    def test_detection_is_case_insensitive(self):
        self.assertTrue(is_common_password("PASSWORD1!"))
        self.assertTrue(is_common_password("Admin123"))

    def test_password_not_in_list_is_not_detected(self):
        self.assertFalse(is_common_password("Str0ng!Pass1"))

    def test_common_password_gets_weak_final_assessment(self):
        result = evaluate_password("password")
        self.assertTrue(result.is_common)
        self.assertEqual(result.strength, StrengthLevel.WEAK)

    def test_all_basic_rules_passed_but_common_password_is_weak(self):
        result = evaluate_password("Password1!")
        self.assertTrue(result.is_common)
        self.assertEqual(result.passed_count, 5)
        self.assertEqual(result.strength, StrengthLevel.WEAK)

    def test_all_basic_rules_passed_and_not_common_is_strong(self):
        result = evaluate_password("Str0ng!Pass1")
        self.assertFalse(result.is_common)
        self.assertEqual(result.strength, StrengthLevel.STRONG)


if __name__ == "__main__":
    unittest.main()
