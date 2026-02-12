"""Google Play Store scraper client wrapper."""

import logging
from google_play_scraper import search, app as gplay_app
from google_play_scraper import reviews as gplay_reviews, Sort

logger = logging.getLogger(__name__)


def search_apps(keyword, count=30):
    """Search Google Play for apps matching keyword."""
    try:
        results = search(keyword, lang="en", country="us", n_hits=count)
        return results
    except Exception as e:
        logger.error("Scraper search failed for '%s': %s", keyword, e)
        return []


def get_app_detail(app_id):
    """Get detailed information for a single app."""
    try:
        result = gplay_app(app_id, lang="en", country="us")
        return result
    except Exception as e:
        logger.error("Scraper detail failed for '%s': %s", app_id, e)
        return None


def enrich_with_details(search_results):
    """Enrich search results with detail data (installs, reviews).

    The search endpoint doesn't return minInstalls or review counts,
    so we fetch detail for each app to get the full picture.
    """
    enriched = []
    for result in search_results:
        app_id = result.get("appId", "")
        if not app_id:
            continue
        detail = get_app_detail(app_id)
        if detail:
            enriched.append(detail)
        else:
            enriched.append(result)
    return enriched


def get_reviews(
    app_id,
    sort_order=Sort.NEWEST,
    count=30,
    continuation_token=None,
    filter_score_with=None,
):
    """Get reviews for an app, optionally filtered by score.

    Args:
        app_id: Google Play app ID
        sort_order: Sort order (Sort.NEWEST, Sort.MOST_RELEVANT, etc.)
        count: Number of reviews to fetch
        continuation_token: Token for pagination
        filter_score_with: List of scores to filter (e.g., [1, 2] for 1-2 star reviews)

    Returns:
        (list of reviews, continuation_token or None)
    """
    try:
        result, token = gplay_reviews(
            app_id,
            lang="en",
            country="us",
            sort=sort_order,
            count=count,
            continuation_token=continuation_token,
            filter_score_with=filter_score_with,
        )
        return result, token
    except Exception as e:
        logger.error("Scraper reviews failed for '%s': %s", app_id, e)
        return [], None
