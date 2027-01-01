import unittest

from slug import initials, slugify, unique_slug


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")


class UniqueSlugTest(unittest.TestCase):
    def test_returns_slug_when_it_is_not_taken(self):
        taken = set()
        self.assertEqual(unique_slug("Red Fox", taken), "red-fox")
        self.assertEqual(taken, set())

    def test_appends_two_when_slug_is_taken(self):
        taken = {"red-fox"}
        self.assertEqual(unique_slug("Red Fox", taken), "red-fox-2")
        self.assertEqual(taken, {"red-fox"})

    def test_appends_first_free_number_after_two_and_three_are_taken(self):
        taken = {"red-fox", "red-fox-2"}
        self.assertEqual(unique_slug("Red Fox", taken), "red-fox-3")
        self.assertEqual(taken, {"red-fox", "red-fox-2"})

    def test_uses_lowest_free_number_when_two_is_available(self):
        taken = {"red-fox", "red-fox-3"}
        self.assertEqual(unique_slug("Red Fox", taken), "red-fox-2")
        self.assertEqual(taken, {"red-fox", "red-fox-3"})

    def test_raises_value_error_for_empty_slug(self):
        taken = set()
        with self.assertRaises(ValueError):
            unique_slug("!!!", taken)
        self.assertEqual(taken, set())


class InitialsTest(unittest.TestCase):
    def test_returns_first_character_of_each_slug_part(self):
        self.assertEqual(initials("Red Fox"), "rf")

    def test_uses_and_from_ampersand_slug(self):
        self.assertEqual(initials("Salt & Pepper"), "sap")

    def test_keeps_leading_digit(self):
        self.assertEqual(initials("2 Blue Jays"), "2bj")

    def test_returns_empty_string_when_slug_is_empty(self):
        self.assertEqual(initials("!!!"), "")
        self.assertEqual(initials(""), "")


if __name__ == "__main__":
    unittest.main()
