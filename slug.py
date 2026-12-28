"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and" and equals signs into "equals", and join its words with hyphens."""
    title = title.replace("&", " and ").replace("=", " equals ")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
