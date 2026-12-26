"""Turn a title into a URL slug."""

import re
import unicodedata


def slugify(title: str) -> str:
    """Lowercase the title and join its words with hyphens."""
    decomposed = unicodedata.normalize("NFD", title.lower())
    without_accents = "".join(
        char for char in decomposed if not unicodedata.combining(char)
    )
    return re.sub(r"[^a-z0-9]+", "-", without_accents).strip("-")
