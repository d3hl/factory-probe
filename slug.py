"""Turn a title into a URL slug."""

import re

import anyascii

MAX_SLUG_LENGTH = 20
CYRILLIC_START = "\u0400"
CYRILLIC_END = "\u052f"


def _transliterate_cyrillic(title: str) -> str:
    """Transliterate Cyrillic characters, dropping the quotes signs would produce."""
    result = []
    for char in title:
        if CYRILLIC_START <= char <= CYRILLIC_END:
            result.append(anyascii.anyascii(char).replace("'", ""))
        else:
            result.append(char)
    return "".join(result)


def slugify(title: str) -> str:
    """Turn a title into a lowercase URL slug of at most 20 characters."""
    normalized = _transliterate_cyrillic(title).replace("&", " and ").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", normalized).strip("-")
    if len(slug) <= MAX_SLUG_LENGTH:
        return slug
    words = slug.split("-")
    if len(words[0]) > MAX_SLUG_LENGTH:
        return words[0][:MAX_SLUG_LENGTH]
    kept = []
    for word in words:
        candidate = "-".join(kept + [word])
        if len(candidate) > MAX_SLUG_LENGTH:
            break
        kept.append(word)
    return "-".join(kept)
