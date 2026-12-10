import unittest

import main


class TestInputValidation(unittest.TestCase):
    def test_empty_string_is_handled(self):
        result = main.evaluate_password("")
        self.assertEqual(result.passed_count, 0)
        self.assertEqual(result.strength, main.StrengthLevel.WEAK)

    def test_whitespace_only_password_is_evaluated(self):
        result = main.evaluate_password("   ")
        self.assertEqual(result.passed_count, 0)
        self.assertEqual(result.strength, main.StrengthLevel.WEAK)

    def test_leading_and_trailing_spaces_are_not_stripped(self):
        # " Aa1!bbb" has length 8 including the leading space, so all rules pass.
        # Stripping would make it length 7 and incorrectly fail.
        result = main.evaluate_password(" Aa1!bbb")
        self.assertEqual(result.passed_count, 5)
        self.assertEqual(result.strength, main.StrengthLevel.STRONG)

    def test_unicode_characters_do_not_crash(self):
        result = main.evaluate_password("Pässwörd1!")
        self.assertEqual(result.strength, main.StrengthLevel.STRONG)

    def test_special_characters_do_not_crash(self):
        result = main.evaluate_password("Str0ng@Pass#1")
        self.assertEqual(result.passed_count, 5)

    def test_long_password_is_handled(self):
        long_password = "A1b2C3d4E5f6G7h8I9j0K1L2m3N4o5P6q7R8s9T0u1V2w3X4!A1b2C3d4E5f6G7h8I9j0K1L2m3N4o5P6q7R8s9T0u1V2w3X4!"
        result = main.evaluate_password(long_password)
        self.assertEqual(result.strength, main.StrengthLevel.STRONG)

    def test_unexpected_input_types_are_handled_gracefully(self):
        result = main.evaluate_password(None)
        self.assertEqual(result.passed_count, 0)
        self.assertEqual(result.strength, main.StrengthLevel.WEAK)


if __name__ == "__main__":
    unittest.main()
