"""Formatting utility functions."""

from datetime import datetime


def format_installs(count):
    """Format install count to human-readable string (e.g. '1.2M+')."""
    if count is None:
        return "N/A"
    if count >= 1_000_000_000:
        return f"{count / 1_000_000_000:.1f}B+"
    if count >= 1_000_000:
        return f"{count / 1_000_000:.1f}M+".replace(".0M", "M")
    if count >= 1_000:
        return f"{count / 1_000:.0f}k+"
    return str(count)


def format_rating(score):
    """Format rating score to one decimal place."""
    if score is None:
        return "N/A"
    return f"{score:.1f}"


def format_date(date_str):
    """Format date string to relative or readable format."""
    if not date_str:
        return "Unknown"
    try:
        dt = datetime.fromisoformat(str(date_str).replace("Z", "+00:00"))
        delta = datetime.now(dt.tzinfo) - dt if dt.tzinfo else datetime.now() - dt
        days = delta.days
        if days == 0:
            return "Today"
        if days == 1:
            return "Yesterday"
        if days < 7:
            return f"{days} days ago"
        if days < 30:
            return f"{days // 7} week{'s' if days // 7 > 1 else ''} ago"
        if days < 365:
            return f"{days // 30} month{'s' if days // 30 > 1 else ''} ago"
        return f"{days // 365} year{'s' if days // 365 > 1 else ''} ago"
    except (ValueError, TypeError):
        return str(date_str)


def format_review_count(count):
    """Format review count (e.g. '15k reviews')."""
    if count is None:
        return "0 reviews"
    if count >= 1_000:
        return f"{count / 1_000:.1f}k reviews".replace(".0k", "k")
    return f"{count} review{'s' if count != 1 else ''}"
