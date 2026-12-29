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

    def test_writes_0_as_zero(self):
        self.assertEqual(slugify("0"), "zero")

    def test_writes_1_as_one(self):
        self.assertEqual(slugify("1"), "one")

    def test_writes_2_as_two(self):
        self.assertEqual(slugify("2"), "two")

    def test_writes_3_as_three(self):
        self.assertEqual(slugify("3"), "three")

    def test_writes_4_as_four(self):
        self.assertEqual(slugify("4"), "four")

    def test_writes_5_as_five(self):
        self.assertEqual(slugify("5"), "five")

    def test_writes_6_as_six(self):
        self.assertEqual(slugify("6"), "six")

    def test_writes_8_as_eight(self):
        self.assertEqual(slugify("8"), "eight")

    def test_writes_9_as_nine(self):
        self.assertEqual(slugify("9"), "nine")

    def test_writes_10_as_ten(self):
        self.assertEqual(slugify("10"), "ten")

    def test_writes_11_as_eleven(self):
        self.assertEqual(slugify("11"), "eleven")

    def test_writes_12_as_twelve(self):
        self.assertEqual(slugify("12"), "twelve")

    def test_writes_13_as_thirteen(self):
        self.assertEqual(slugify("13"), "thirteen")

    def test_writes_14_as_fourteen(self):
        self.assertEqual(slugify("14"), "fourteen")

    def test_writes_15_as_fifteen(self):
        self.assertEqual(slugify("15"), "fifteen")

    def test_writes_16_as_sixteen(self):
        self.assertEqual(slugify("16"), "sixteen")

    def test_writes_17_as_seventeen(self):
        self.assertEqual(slugify("17"), "seventeen")

    def test_writes_18_as_eighteen(self):
        self.assertEqual(slugify("18"), "eighteen")

    def test_writes_19_as_nineteen(self):
        self.assertEqual(slugify("19"), "nineteen")

    def test_writes_20_as_twenty(self):
        self.assertEqual(slugify("20"), "twenty")

    def test_writes_21_as_twenty_one(self):
        self.assertEqual(slugify("21"), "twenty-one")

    def test_writes_30_as_thirty(self):
        self.assertEqual(slugify("30"), "thirty")

    def test_writes_40_as_forty(self):
        self.assertEqual(slugify("40"), "forty")

    def test_writes_50_as_fifty(self):
        self.assertEqual(slugify("50"), "fifty")

    def test_writes_60_as_sixty(self):
        self.assertEqual(slugify("60"), "sixty")

    def test_writes_70_as_seventy(self):
        self.assertEqual(slugify("70"), "seventy")

    def test_writes_80_as_eighty(self):
        self.assertEqual(slugify("80"), "eighty")

    def test_writes_90_as_ninety(self):
        self.assertEqual(slugify("90"), "ninety")

    def test_writes_99_as_ninety_nine(self):
        self.assertEqual(slugify("99"), "ninety-nine")

    def test_writes_100_as_one_hundred(self):
        self.assertEqual(slugify("100"), "one-hundred")

    def test_writes_101_as_one_hundred_one(self):
        self.assertEqual(slugify("101"), "one-hundred-one")

    def test_writes_110_as_one_hundred_ten(self):
        self.assertEqual(slugify("110"), "one-hundred-ten")

    def test_writes_115_as_one_hundred_fifteen(self):
        self.assertEqual(slugify("115"), "one-hundred-fifteen")

    def test_writes_342_as_three_hundred_forty_two(self):
        self.assertEqual(slugify("342"), "three-hundred-forty-two")

    def test_writes_999_as_nine_hundred_ninety_nine(self):
        self.assertEqual(slugify("999"), "nine-hundred-ninety-nine")

    def test_writes_1000_as_one_thousand(self):
        self.assertEqual(slugify("1000"), "one-thousand")

    def test_writes_1001_as_one_thousand_one(self):
        self.assertEqual(slugify("1001"), "one-thousand-one")

    def test_writes_1010_as_one_thousand_ten(self):
        self.assertEqual(slugify("1010"), "one-thousand-ten")

    def test_writes_1100_as_one_thousand_one_hundred(self):
        self.assertEqual(slugify("1100"), "one-thousand-one-hundred")

    def test_writes_1234_as_one_thousand_two_hundred_thirty_four(self):
        self.assertEqual(slugify("1234"), "one-thousand-two-hundred-thirty-four")

    def test_writes_9999_as_nine_thousand_nine_hundred_ninety_nine(self):
        self.assertEqual(slugify("9999"), "nine-thousand-nine-hundred-ninety-nine")

    def test_writes_number_within_words(self):
        self.assertEqual(slugify("Top 25 Songs"), "top-twenty-five-songs")

    def test_writes_number_before_word(self):
        self.assertEqual(slugify("101 Ideas"), "one-hundred-one-ideas")

    def test_writes_number_in_phrase(self):
        self.assertEqual(slugify("Room 1234"), "room-one-thousand-two-hundred-thirty-four")

    def test_keeps_number_above_9999(self):
        self.assertEqual(slugify("Route 12345"), "route-12345")

    def test_keeps_digit_touching_unicode_letter(self):
        self.assertEqual(slugify("Café7"), "caf-7")


if __name__ == "__main__":
    unittest.main()
