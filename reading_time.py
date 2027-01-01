"""Count words and estimate how long text takes to read."""

import math

WORDS_PER_MINUTE = 200


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def longest_word(text: str) -> str:
    """Return the longest whitespace-separated word in text, first on ties."""
    words = text.split()
    return max(words, key=len) if words else ""


def reading_time(text: str) -> str:
    """Return a reading-time label, rounded up to a whole minute with a minimum of one."""
    minutes = max(1, math.ceil(word_count(text) / WORDS_PER_MINUTE))
    return f"{minutes} min read"
