"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, leave out ampersands, and join its words with hyphens."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
