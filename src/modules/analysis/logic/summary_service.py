"""Summary service — AI-powered review analysis."""

from src.core.network.ai_client import generate_summary
from src.core.utils.cache import get_cached, set_cached


def generate_ai_summary(app_id, reviews):
    """Generate or retrieve cached AI summary for an app's reviews.

    Args:
        app_id: The app identifier.
        reviews: List of ReviewDTO objects.

    Returns:
        Dict with 'summary' and 'pain_points'.
    """
    cache_key = f"ai_summary_{app_id}"
    cached = get_cached(cache_key)
    if cached:
        return cached

    reviews_text = "\n---\n".join(
        f"[{r.score} stars] {r.content}" for r in reviews[:20] if r.content
    )
    result = generate_summary(reviews_text)
    if not result.get("error"):
        set_cached(cache_key, result)
    return result
