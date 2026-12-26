import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_keeps_base_letter_of_accented_characters(self):
        self.assertEqual(slugify("Café"), "cafe")


if __name__ == "__main__":
    unittest.main()
