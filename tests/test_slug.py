import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    @unittest.skip("revisit later")
    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_turns_equals_sign_between_words_into_equals(self):
        self.assertEqual(slugify("Two = Pair"), "two-equals-pair")

    def test_turns_equals_sign_between_characters_into_equals(self):
        self.assertEqual(slugify("Two=Pair"), "two-equals-pair")


if __name__ == "__main__":
    unittest.main()
