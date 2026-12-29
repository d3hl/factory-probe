"""Turn a title into a URL slug."""

import re


DIGITS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and", write single digits as words, and join its words with hyphens."""
    text = title.replace("&", " and ").lower()
    text = re.sub(r"(?<![a-z0-9])[0-9](?![a-z0-9])", lambda match: DIGITS[int(match.group())], text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")
