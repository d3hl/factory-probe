import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_removes_spaced_ampersand_between_words(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-pepper")

    def test_removes_unspaced_ampersand_between_words(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-pepper")

    def test_leaves_out_ampersand_between_words(self):
        self.assertEqual(slugify("Rock & Roll"), "rock-roll")

    def test_leaves_out_ampersand_between_characters(self):
        self.assertEqual(slugify("Rock&Roll"), "rock-roll")


if __name__ == "__main__":
    unittest.main()
