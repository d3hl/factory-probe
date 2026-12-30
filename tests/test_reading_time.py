import unittest

from reading_time import word_count


class WordCountTest(unittest.TestCase):
    def test_counts_space_separated_words(self):
        self.assertEqual(word_count("The quick red fox"), 4)

    def test_treats_spaces_tabs_and_line_breaks_as_whitespace(self):
        self.assertEqual(word_count("  The quick\n\nred\tfox "), 4)

    def test_counts_hyphenated_text_as_one_word(self):
        self.assertEqual(word_count("well-known fox"), 2)

    def test_counts_a_separate_ampersand_as_a_word(self):
        self.assertEqual(word_count("Salt & Pepper"), 3)

    def test_returns_zero_for_empty_and_whitespace_only_text(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(word_count(" \n\t "), 0)


if __name__ == "__main__":
    unittest.main()
