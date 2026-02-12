"""Home route — GET /."""

from flask import Blueprint, render_template

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def index():
    """Render the search dashboard home page."""
    return render_template("home.html")
