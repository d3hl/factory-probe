import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_drops_punctuation_between_words(self):
        self.assertEqual(slugify("Hello, World!"), "hello_world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt_and_pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt_and_pepper")

    def test_joins_words_with_underscores(self):
        self.assertEqual(slugify("Lunch Time"), "lunch_time")

    def test_leaves_no_underscore_at_either_end(self):
        self.assertEqual(slugify("  Late  Lunch!  "), "late_lunch")


if __name__ == "__main__":
    unittest.main()
