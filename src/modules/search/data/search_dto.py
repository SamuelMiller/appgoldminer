"""AppCardDTO — data transfer object for search result cards."""

from dataclasses import dataclass


@dataclass
class AppCardDTO:
    """Represents an app card in the search results grid."""

    app_id: str = ""
    title: str = ""
    developer: str = ""
    icon: str = ""
    score: float = 0.0
    min_installs: int = 0
    reviews: int = 0
    genre: str = ""
    is_goldmine: bool = False

    @classmethod
    def from_scraper(cls, raw):
        """Build DTO from google-play-scraper result dict."""
        from src.core.utils.goldmine import is_goldmine

        return cls(
            app_id=raw.get("appId", ""),
            title=raw.get("title", "Unknown"),
            developer=raw.get("developer", "Unknown"),
            icon=raw.get("icon", ""),
            score=raw.get("score") or 0.0,
            min_installs=raw.get("minInstalls") or 0,
            reviews=raw.get("reviews") or 0,
            genre=raw.get("genre", ""),
            is_goldmine=is_goldmine(raw),
        )
