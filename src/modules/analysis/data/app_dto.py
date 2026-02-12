"""AppDetailDTO — data transfer object for app detail view."""

from dataclasses import dataclass


@dataclass
class AppDetailDTO:
    """Full app detail for the detail page sidebar."""

    app_id: str = ""
    title: str = ""
    developer: str = ""
    developer_url: str = ""
    icon: str = ""
    score: float = 0.0
    min_installs: int = 0
    reviews: int = 0
    genre: str = ""
    description: str = ""
    url: str = ""
    updated: str = ""
    version: str = ""
    is_goldmine: bool = False

    @classmethod
    def from_scraper(cls, raw):
        """Build DTO from google-play-scraper app detail dict."""
        from src.core.utils.goldmine import is_goldmine

        return cls(
            app_id=raw.get("appId", ""),
            title=raw.get("title", "Unknown"),
            developer=raw.get("developer", "Unknown"),
            developer_url=raw.get("developerWebsite", ""),
            icon=raw.get("icon", ""),
            score=raw.get("score") or 0.0,
            min_installs=raw.get("minInstalls") or 0,
            reviews=raw.get("reviews") or 0,
            genre=raw.get("genre", ""),
            description=raw.get("description", ""),
            url=raw.get("url", ""),
            updated=raw.get("updated", ""),
            version=raw.get("version", ""),
            is_goldmine=is_goldmine(raw),
        )
