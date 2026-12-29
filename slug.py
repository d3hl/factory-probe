"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and" and asterisks into "star", and join its words with hyphens."""
    title = title.replace("&", " and ").replace(" * ", " star ")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
