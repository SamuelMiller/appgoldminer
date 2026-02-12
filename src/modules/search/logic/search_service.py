"""Search service — business logic for app search."""

from src.core.network.scraper_client import search_apps as scraper_search
from src.core.network.scraper_client import enrich_with_details
from src.modules.search.data.search_dto import AppCardDTO


def search_apps(keyword, count=30):
    """Search for apps and return list of AppCardDTO with full data."""
    raw_results = scraper_search(keyword, count=count)
    enriched = enrich_with_details(raw_results)
    return [AppCardDTO.from_scraper(r) for r in enriched]
