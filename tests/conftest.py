"""Pytest configuration and shared fixtures."""

import pytest
from src.app import create_app
from src.app.config import Config


class TestConfig(Config):
    """Test configuration."""

    TESTING = True
    SECRET_KEY = "test-secret-key"
    ZAI_API_KEY = "test-key"


@pytest.fixture()
def app():
    """Create application for testing."""
    application = create_app(TestConfig)
    yield application


@pytest.fixture()
def client(app):
    """Create test client."""
    return app.test_client()
