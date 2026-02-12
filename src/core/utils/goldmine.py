"""Goldmine classification logic."""


def is_goldmine(app):
    """Determine if an app is a goldmine opportunity.

    Criteria: rating < 3.5 AND installs >= 100,000.
    """
    if isinstance(app, dict):
        score = app.get("score") or 0.0
        installs = app.get("minInstalls") or 0
    else:
        score = getattr(app, "score", 0.0) or 0.0
        installs = getattr(app, "min_installs", 0) or 0
    return score < 3.5 and installs >= 100_000
