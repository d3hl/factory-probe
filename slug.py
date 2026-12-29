"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and", and join its words with underscores."""
    return re.sub(r"[^a-z0-9]+", "_", title.replace("&", " and ").lower()).strip("_")
