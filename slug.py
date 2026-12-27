"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title and join its words with hyphens."""
    text = re.sub(r"(?<=[a-z0-9])['\u2019](?=[a-z0-9])", "", title.lower())
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")
