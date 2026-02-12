"""Sort logic for search results."""

SORT_KEYS = {
    "relevance": lambda a: 0,
    "rating_asc": lambda a: a.score,
    "rating_desc": lambda a: -a.score,
    "installs_desc": lambda a: -a.min_installs,
    "reviews_desc": lambda a: -a.reviews,
}


def sort_results(apps, sort_key="relevance"):
    """Sort a list of AppCardDTO by the given key."""
    key_fn = SORT_KEYS.get(sort_key, SORT_KEYS["relevance"])
    return sorted(apps, key=key_fn)
