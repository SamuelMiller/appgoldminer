"""Review service — fetch and filter negative reviews."""

from google_play_scraper import Sort
from src.core.network.scraper_client import get_reviews as scraper_reviews
from src.modules.analysis.data.review_dto import ReviewDTO

SORT_MAP = {
    "newest": Sort.NEWEST,
    "most_relevant": Sort.MOST_RELEVANT,
}


def get_negative_reviews(app_id, sort_key="newest", count=30, token=None):
    """Get 1-2 star reviews for an app.

    Since the Play Store API only accepts a single score filter at a time,
    we fetch 1-star and 2-star reviews separately and combine them.

    Note: Pagination tokens don't work well with combined fetches, so
    this function returns None for the continuation token.

    Returns (list[ReviewDTO], continuation_token).
    """
    sort_order = SORT_MAP.get(sort_key, Sort.NEWEST)
    per_score = count // 2  # Split count between 1-star and 2-star reviews

    # Fetch 1-star reviews
    one_star, _ = scraper_reviews(
        app_id,
        sort_order=sort_order,
        count=per_score,
        filter_score_with=1,
    )

    # Fetch 2-star reviews
    two_star, _ = scraper_reviews(
        app_id,
        sort_order=sort_order,
        count=per_score,
        filter_score_with=2,
    )

    # Combine and convert to DTOs
    raw_reviews = one_star + two_star
    dtos = [ReviewDTO.from_scraper(r) for r in raw_reviews]
    return dtos, None  # No pagination token for combined fetch
