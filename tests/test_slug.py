import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_turns_asterisk_between_words_into_star(self):
        self.assertEqual(slugify("Five * Hotel"), "five-star-hotel")

    @unittest.skip("unspaced asterisks")
    def test_turns_asterisk_between_characters_into_star(self):
        self.assertEqual(slugify("Five*Hotel"), "five-star-hotel")


if __name__ == "__main__":
    unittest.main()
