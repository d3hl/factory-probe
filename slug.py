"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and" and at signs into "at", and join its words with hyphens."""
    title = title.replace("&", " and ").replace("@", " at ")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
