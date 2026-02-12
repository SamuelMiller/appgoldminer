"""Detail service — fetch full app information."""

from src.core.network.scraper_client import get_app_detail as scraper_detail
from src.modules.analysis.data.app_dto import AppDetailDTO


def get_app_detail(app_id):
    """Get detailed app information as AppDetailDTO."""
    raw = scraper_detail(app_id)
    if raw is None:
        return None
    return AppDetailDTO.from_scraper(raw)
