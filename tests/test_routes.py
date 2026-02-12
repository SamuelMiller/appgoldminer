"""Smoke tests — all routes return expected status codes."""

from unittest.mock import patch


def test_home_returns_200(client):
    """Home page returns 200."""
    response = client.get("/")
    assert response.status_code == 200


def test_search_empty_returns_200(client):
    """Search page without keyword returns 200."""
    response = client.get("/search")
    assert response.status_code == 200


@patch("src.modules.search.logic.search_service.scraper_search", return_value=[])
def test_search_with_keyword_returns_200(mock_search, client):
    """Search page with keyword returns 200."""
    response = client.get("/search?q=test")
    assert response.status_code == 200
    mock_search.assert_called_once_with("test", count=30)


def test_api_search_empty_returns_json(client):
    """API search without keyword returns empty JSON."""
    response = client.get("/api/search")
    assert response.status_code == 200
    data = response.get_json()
    assert data["apps"] == []
    assert data["total"] == 0


@patch("src.modules.search.logic.search_service.scraper_search", return_value=[])
def test_api_search_with_keyword_returns_json(mock_search, client):
    """API search with keyword returns JSON structure."""
    response = client.get("/api/search?q=fitness")
    assert response.status_code == 200
    data = response.get_json()
    assert "apps" in data
    assert "total" in data
    assert "has_more" in data


def test_api_export_no_keyword_returns_400(client):
    """Export without keyword returns 400."""
    response = client.get("/api/export")
    assert response.status_code == 400


def test_app_detail_invalid_id_returns_200(client):
    """Detail page with invalid app ID returns 200 with error state."""
    response = client.get("/app/nonexistent.app.id")
    assert response.status_code == 200
