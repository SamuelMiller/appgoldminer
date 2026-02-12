"""Export route — GET /api/export."""

from flask import Blueprint, request, Response
from src.modules.search import search_apps
from src.modules.export import build_csv

export_bp = Blueprint("export", __name__)


@export_bp.route("/api/export")
def export_csv():
    """Export search results as CSV download."""
    keyword = request.args.get("q", "").strip()
    if not keyword:
        return Response("No keyword provided", status=400)

    apps = search_apps(keyword)
    csv_data = build_csv(apps)

    return Response(
        csv_data.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": f'attachment; filename="goldminer_{keyword}.csv"'
        },
    )
