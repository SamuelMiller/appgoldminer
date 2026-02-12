"""Search routes — GET /search, GET /api/search."""

import dataclasses
from flask import Blueprint, render_template, request, jsonify
from src.modules.search import search_apps, sort_results

search_bp = Blueprint("search", __name__)


@search_bp.route("/search")
def search_page():
    """Render the search results page (server-side)."""
    keyword = request.args.get("q", "").strip()
    if not keyword:
        return render_template("search_results.html", keyword="", apps=[], total=0)

    apps = search_apps(keyword)
    return render_template(
        "search_results.html",
        keyword=keyword,
        apps=apps,
        total=len(apps),
        goldmine_count=sum(1 for a in apps if a.is_goldmine),
    )


@search_bp.route("/api/search")
def api_search():
    """JSON API for AJAX search with pagination and sorting."""
    keyword = request.args.get("q", "").strip()
    sort_key = request.args.get("sort", "relevance")
    page = int(request.args.get("page", 1))
    per_page = 12

    if not keyword:
        return jsonify({"apps": [], "total": 0, "page": page})

    apps = search_apps(keyword)
    apps = sort_results(apps, sort_key)

    start = (page - 1) * per_page
    end = start + per_page
    page_apps = apps[start:end]

    return jsonify(
        {
            "apps": [dataclasses.asdict(a) for a in page_apps],
            "total": len(apps),
            "page": page,
            "has_more": end < len(apps),
            "goldmine_count": sum(1 for a in apps if a.is_goldmine),
        }
    )
