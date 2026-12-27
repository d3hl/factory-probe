import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_shortens_long_title_to_whole_words(self):
        self.assertEqual(slugify("Seven Purple Elephants Dancing"), "seven-purple")

    def test_allows_slug_of_exactly_twenty_characters(self):
        self.assertEqual(slugify("Abcdefghij Klmnopqrs"), "abcdefghij-klmnopqrs")

    def test_cuts_first_word_longer_than_twenty_characters(self):
        self.assertEqual(
            slugify("Supercalifragilisticexpialidocious"),
            "supercalifragilistic",
        )

    def test_transliterates_cyrillic(self):
        self.assertEqual(slugify("Привет"), "privet")

    def test_transliterates_cyrillic_range_boundaries(self):
        self.assertEqual(slugify("Ѐԯ"), "el")

    def test_does_not_split_word_at_soft_sign(self):
        self.assertEqual(slugify("Мальчик"), "malchik")

    def test_does_not_split_word_at_hard_sign(self):
        self.assertEqual(slugify("Съезд"), "sezd")

    def test_keeps_quote_marks_in_title_as_word_separators(self):
        self.assertEqual(slugify("Bob's \"Big\" Title"), "bob-s-big-title")

    def test_does_not_transliterate_non_cyrillic_characters(self):
        self.assertEqual(slugify("Café Ω"), "caf")

    def test_shortens_after_transliterating_cyrillic(self):
        self.assertEqual(
            slugify("Привет мир как дела сегодня"),
            "privet-mir-kak-dela",
        )


if __name__ == "__main__":
    unittest.main()
