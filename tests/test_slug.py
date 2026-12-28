import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_turns_hash_between_words_into_number(self):
        self.assertEqual(slugify("Room # Nine"), "room-number-nine")

    def test_turns_hash_between_characters_into_number(self):
        self.assertEqual(slugify("Room#Nine"), "room-number-nine")

    def test_turns_hash_at_the_end_into_number(self):
        self.assertEqual(slugify("C#"), "c-number")

    def test_turns_hash_at_the_start_into_number(self):
        self.assertEqual(slugify("#One"), "number-one")


if __name__ == "__main__":
    unittest.main()
