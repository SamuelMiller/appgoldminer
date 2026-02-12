"""Session-based cache helpers."""

import time
from flask import session, current_app


def get_cached(key):
    """Retrieve a cached value from session if still valid."""
    cache = session.get("_cache", {})
    entry = cache.get(key)
    if entry is None:
        return None
    ttl = current_app.config.get("CACHE_TTL_SECONDS", 1800)
    if time.time() - entry["ts"] > ttl:
        cache.pop(key, None)
        session["_cache"] = cache
        return None
    return entry["data"]


def set_cached(key, data):
    """Store a value in the session cache with timestamp."""
    cache = session.get("_cache", {})
    cache[key] = {"data": data, "ts": time.time()}
    session["_cache"] = cache


def is_cache_valid(key):
    """Check if a cache entry exists and hasn't expired."""
    return get_cached(key) is not None
