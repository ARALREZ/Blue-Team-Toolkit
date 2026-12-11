"""Unit tests for the basic password rule checks."""

import unittest

from password_checker import check_password_rules


def passed_labels(password: str) -> set:
    """Return the set of rule labels that passed for the given password."""
    return {check.label for check in check_password_rules(password) if check.passed}


class PasswordRulesTestCase(unittest.TestCase):
    """Tests for the individual basic password rules."""

    def test_minimum_length_rule_boundary(self):
        # Exactly at the minimum length (8) -> passes.
        self.assertIn("At least 8 characters long", passed_labels("Ab1!efgh"))
        # One character below the minimum -> fails.
        self.assertNotIn("At least 8 characters long", passed_labels("Ab1!efg"))

    def test_uppercase_detection(self):
        self.assertNotIn("Contains an uppercase letter", passed_labels("abcdefg1!"))
        self.assertIn("Contains an uppercase letter", passed_labels("Abcdefg1!"))

    def test_lowercase_detection(self):
        self.assertNotIn("Contains a lowercase letter", passed_labels("ABCDEFG1!"))
        self.assertIn("Contains a lowercase letter", passed_labels("Abcdefg1!"))

    def test_digit_detection(self):
        self.assertNotIn("Contains a digit", passed_labels("Abcdefg!"))
        self.assertIn("Contains a digit", passed_labels("Abcdefg1!"))

    def test_special_character_detection(self):
        self.assertNotIn("Contains a special character", passed_labels("Abcdefg1"))
        self.assertIn("Contains a special character", passed_labels("Abcdef1!"))

    def test_multiple_rules_pass_simultaneously(self):
        labels = passed_labels("Password1!")
        self.assertEqual(
            labels,
            {
                "At least 8 characters long",
                "Contains an uppercase letter",
                "Contains a lowercase letter",
                "Contains a digit",
                "Contains a special character",
            },
        )


if __name__ == "__main__":
    unittest.main()
