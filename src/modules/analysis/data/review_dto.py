"""ReviewDTO — data transfer object for individual reviews."""

from dataclasses import dataclass


@dataclass
class ReviewDTO:
    """Represents a single user review."""

    review_id: str = ""
    username: str = ""
    avatar: str = ""
    score: int = 0
    content: str = ""
    thumbs_up: int = 0
    date: str = ""
    reply_content: str = ""
    app_version: str = ""

    @classmethod
    def from_scraper(cls, raw):
        """Build DTO from google-play-scraper review dict."""
        return cls(
            review_id=raw.get("reviewId", ""),
            username=raw.get("userName", "Anonymous"),
            avatar=raw.get("userImage", ""),
            score=raw.get("score", 0),
            content=raw.get("content", ""),
            thumbs_up=raw.get("thumbsUpCount", 0),
            date=str(raw.get("at", "")),
            reply_content=raw.get("replyContent", "") or "",
            app_version=raw.get("reviewCreatedVersion", "") or "",
        )
