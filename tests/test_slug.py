import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_keeps_word_whole_with_straight_apostrophe(self):
        self.assertEqual(slugify("Don't Stop"), "dont-stop")

    def test_keeps_word_whole_with_curly_apostrophe(self):
        self.assertEqual(slugify("Don\u2019t Stop"), "dont-stop")

    def test_drops_apostrophes_between_words(self):
        self.assertEqual(slugify("Rock 'n' Roll"), "rock-n-roll")


if __name__ == "__main__":
    unittest.main()
