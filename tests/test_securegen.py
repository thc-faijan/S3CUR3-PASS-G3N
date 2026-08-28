import unittest

import SecureGen


class SecureGenTests(unittest.TestCase):
    def setUp(self):
        SecureGen.options.length = 20
        SecureGen.options.upper = True
        SecureGen.options.lower = True
        SecureGen.options.digits = True
        SecureGen.options.special = True
        SecureGen.options.special_chars = SecureGen.DEFAULT_SPECIAL
        SecureGen.options.avoid_ambiguous = False
        SecureGen.options.exclude_chars = ""
        SecureGen.options.min_numbers = 2
        SecureGen.options.min_special = 2
        SecureGen.history.clear()

    def test_password_length(self):
        password = SecureGen.generate_password()
        self.assertEqual(len(password), 20)

    def test_minimum_numbers(self):
        SecureGen.options.length = 30
        SecureGen.options.min_numbers = 8
        password = SecureGen.generate_password()
        self.assertGreaterEqual(
            sum(c.isdigit() for c in password), 8
        )

    def test_minimum_special(self):
        SecureGen.options.length = 30
        SecureGen.options.min_special = 7
        password = SecureGen.generate_password()
        self.assertGreaterEqual(
            sum(c in SecureGen.options.special_chars for c in password), 7
        )

    def test_ambiguous_characters_are_removed(self):
        SecureGen.options.length = 64
        SecureGen.options.avoid_ambiguous = True
        password = SecureGen.generate_password()
        for character in SecureGen.AMBIGUOUS_CHARS:
            self.assertNotIn(character, password)

    def test_excluded_characters_are_removed(self):
        SecureGen.options.length = 64
        SecureGen.options.exclude_chars = "ABCxyz123!@"
        password = SecureGen.generate_password()
        for character in SecureGen.options.exclude_chars:
            self.assertNotIn(character, password)

    def test_disabled_categories_are_not_used(self):
        SecureGen.options.length = 30
        SecureGen.options.upper = False
        SecureGen.options.lower = True
        SecureGen.options.digits = False
        SecureGen.options.special = False
        SecureGen.options.min_numbers = 0
        SecureGen.options.min_special = 0
        password = SecureGen.generate_password()
        self.assertTrue(password.islower())

    def test_impossible_minimums_are_rejected(self):
        SecureGen.options.length = 10
        SecureGen.options.min_numbers = 6
        SecureGen.options.min_special = 5
        valid, _ = SecureGen.validate_options()
        self.assertFalse(valid)

    def test_disabled_required_category_is_rejected(self):
        SecureGen.options.digits = False
        SecureGen.options.min_numbers = 1
        valid, _ = SecureGen.validate_options()
        self.assertFalse(valid)

    def test_history_is_limited_to_ten(self):
        for _ in range(15):
            SecureGen.add_history(SecureGen.generate_password())
        self.assertEqual(len(SecureGen.history), 10)

    def test_entropy_is_positive(self):
        password = SecureGen.generate_password()
        self.assertGreater(SecureGen.estimated_entropy(password), 0)


if __name__ == "__main__":
    unittest.main()
