import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_writes_single_digit_as_word(self):
        self.assertEqual(slugify("7 Days"), "seven-days")

    def test_keeps_digit_that_touches_a_letter(self):
        self.assertEqual(slugify("Mp3 Player"), "mp3-player")

    def test_keeps_number_with_leading_zero(self):
        self.assertEqual(slugify("Agent 007"), "agent-007")


if __name__ == "__main__":
    unittest.main()
