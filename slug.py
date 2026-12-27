"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and", and join its words with hyphens."""
    if not isinstance(title, str):
        raise TypeError(f"title must be a string, got {type(title).__name__}")
    return re.sub(r"[^a-z0-9]+", "-", title.replace("&", " and ").lower()).strip("-")
