"""AppGoldMiner Flask application factory."""

import os
from flask import Flask
from jinja2 import ChoiceLoader, FileSystemLoader
from .config import Config


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(__file__), "templates"),
        static_folder=os.path.join(os.path.dirname(__file__), "static"),
    )
    app.config.from_object(config_class)

    # Add core/ui and module ui macros to the Jinja2 template search path
    core_ui_path = os.path.join(os.path.dirname(__file__), "..", "core", "ui")
    search_ui_path = os.path.join(
        os.path.dirname(__file__), "..", "modules", "search", "ui"
    )
    analysis_ui_path = os.path.join(
        os.path.dirname(__file__), "..", "modules", "analysis", "ui"
    )
    app.jinja_loader = ChoiceLoader(
        [
            app.jinja_loader,
            FileSystemLoader(os.path.abspath(core_ui_path)),
            FileSystemLoader(os.path.abspath(search_ui_path)),
            FileSystemLoader(os.path.abspath(analysis_ui_path)),
        ]
    )
    app.jinja_env.add_extension("jinja2.ext.do")

    _register_blueprints(app)
    _register_template_helpers(app)

    return app


def _register_blueprints(app):
    from .routes.home import home_bp
    from .routes.search import search_bp
    from .routes.detail import detail_bp
    from .routes.export import export_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(detail_bp)
    app.register_blueprint(export_bp)


def _register_template_helpers(app):
    from src.core.utils.formatting import (
        format_installs,
        format_rating,
        format_date,
        format_review_count,
    )
    from src.core.utils.goldmine import is_goldmine

    app.jinja_env.globals.update(
        format_installs=format_installs,
        format_rating=format_rating,
        format_date=format_date,
        format_review_count=format_review_count,
        is_goldmine=is_goldmine,
    )
