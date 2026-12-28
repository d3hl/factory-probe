import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_turns_at_sign_between_words_into_at(self):
        self.assertEqual(slugify("Lunch @ Noon"), "lunch-at-noon")

    def test_turns_at_sign_between_characters_into_at(self):
        self.assertEqual(slugify("Lunch@Noon"), "lunch-at-noon")


if __name__ == "__main__":
    unittest.main()
