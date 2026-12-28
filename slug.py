"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and" and percent signs into "percent", and join its words with hyphens."""
    title = title.replace("&", " and ").replace("%", " percent ")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
