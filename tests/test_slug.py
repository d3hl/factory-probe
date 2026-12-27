import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_turns_percent_sign_into_percent(self):
        self.assertEqual(slugify("Fifty % Off"), "fifty-percent-off")

    def test_turns_trailing_percent_sign_into_separate_word(self):
        self.assertEqual(slugify("50%"), "50-percent")

    def test_turns_percent_sign_between_characters_into_percent(self):
        self.assertEqual(slugify("50%Off"), "50-percent-off")


if __name__ == "__main__":
    unittest.main()
