"""Turn a title into a URL slug."""

import re


ONES = (
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
)
TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
NUMBER = re.compile(r"(?<![^\W_])[0-9]+(?![^\W_])")


def _under_hundred(number: int) -> list[str]:
    if number < 20:
        return [ONES[number]]
    words = [TENS[number // 10]]
    if number % 10:
        words.append(ONES[number % 10])
    return words


def _number_to_words(number: int) -> str:
    if number == 0:
        return ONES[0]
    words = []
    if number >= 1000:
        words.extend([ONES[number // 1000], "thousand"])
        number %= 1000
    if number >= 100:
        words.extend([ONES[number // 100], "hundred"])
        number %= 100
    if number:
        words.extend(_under_hundred(number))
    return "-".join(words)


def _replace_number(match: re.Match[str]) -> str:
    digits = match.group()
    if digits != "0" and digits.startswith("0"):
        return digits
    number = int(digits)
    if number > 9999:
        return digits
    return _number_to_words(number)


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and", write numbers from 0 to 9999 as words, and join its words with hyphens."""
    text = title.replace("&", " and ").lower()
    text = NUMBER.sub(_replace_number, text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")
