"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn "&" into "and" and "@" into "at", and join its words with hyphens."""
    text = title.replace("&", " and ").replace("@", " at ").lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")
