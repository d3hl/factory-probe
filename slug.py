"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and" and hashes into "number", and join its words with hyphens."""
    return re.sub(
        r"[^a-z0-9]+", "-", title.replace("&", " and ").replace("#", " number ").lower()
    ).strip("-")
