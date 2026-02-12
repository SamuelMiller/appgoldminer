"""Detail routes — GET /app/<id>, /api/app/<id>/reviews, /api/app/<id>/summary."""

import dataclasses
from flask import Blueprint, render_template, request, jsonify
from src.modules.analysis import (
    get_app_detail,
    get_negative_reviews,
    generate_ai_summary,
)

detail_bp = Blueprint("detail", __name__)


@detail_bp.route("/app/<app_id>")
def app_detail(app_id):
    """Render the app detail page."""
    from_search = request.args.get("from_search", "")
    app_data = get_app_detail(app_id)

    if app_data is None:
        return render_template(
            "app_detail.html",
            app=None,
            from_search=from_search,
            error="App not found",
        )

    reviews, _ = get_negative_reviews(app_id, count=20)
    return render_template(
        "app_detail.html",
        app=app_data,
        reviews=reviews,
        from_search=from_search,
    )


@detail_bp.route("/api/app/<app_id>/reviews")
def api_reviews(app_id):
    """JSON API for paginated negative reviews."""
    sort_key = request.args.get("sort", "newest")
    page = int(request.args.get("page", 1))
    count = 10

    reviews, token = get_negative_reviews(app_id, sort_key=sort_key, count=count * page)
    start = (page - 1) * count
    page_reviews = reviews[start : start + count]

    return jsonify(
        {
            "reviews": [dataclasses.asdict(r) for r in page_reviews],
            "page": page,
            "has_more": len(reviews) > page * count,
        }
    )


@detail_bp.route("/api/app/<app_id>/summary")
def api_summary(app_id):
    """JSON API for AI-generated review summary."""
    reviews, _ = get_negative_reviews(app_id, count=20)
    result = generate_ai_summary(app_id, reviews)
    return jsonify(result)
