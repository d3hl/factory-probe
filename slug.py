"""Turn a title into a URL slug."""

import re


def slugify(title: str) -> str:
    """Lowercase the title, turn ampersands into "and", and join its words with hyphens."""
    return re.sub(r"[^a-z0-9]+", "-", title.replace("&", " and ").lower()).strip("-")


def initials(title: str) -> str:
    """Return the first character of each part of the title's slug, joined without a separator."""
    return "".join(part[0] for part in slugify(title).split("-") if part)


def unique_slug(title: str, taken) -> str:
    """Return the slug for the title, or the first free hyphen-numbered variant."""
    slug = slugify(title)
    if not slug:
        raise ValueError("title produces an empty slug")
    if slug not in taken:
        return slug
    number = 2
    while f"{slug}-{number}" in taken:
        number += 1
    return f"{slug}-{number}"


def unique_slugs(titles) -> list[str]:
    """Return a list of slugs, one per title, all different from each other."""
    taken = set()
    slugs = []
    for title in titles:
        slug = unique_slug(title, taken)
        taken.add(slug)
        slugs.append(slug)
    return slugs
