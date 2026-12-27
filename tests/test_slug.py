import unittest

from slug import slugify


class SlugifyTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_turns_ampersand_between_words_into_and(self):
        self.assertEqual(slugify("Salt & Pepper"), "salt-and-pepper")

    def test_turns_ampersand_between_characters_into_and(self):
        self.assertEqual(slugify("Salt&Pepper"), "salt-and-pepper")

    def test_raises_type_error_for_none_title(self):
        with self.assertRaises(TypeError) as context:
            slugify(None)
        self.assertTrue(str(context.exception))

    def test_raises_type_error_for_integer_title(self):
        with self.assertRaises(TypeError) as context:
            slugify(42)
        self.assertTrue(str(context.exception))


if __name__ == "__main__":
    unittest.main()
