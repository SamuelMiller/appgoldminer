"""End-to-end flow tests — simulate full user journeys with mocked scraper."""

from unittest.mock import patch

FAKE_APP_RAW = {
    "appId": "com.test.goldmine",
    "title": "Test Goldmine App",
    "developer": "Test Dev",
    "icon": "https://example.com/icon.png",
    "score": 2.1,
    "minInstalls": 500_000,
    "reviews": 12_000,
    "genre": "Tools",
    "url": "https://play.google.com/store/apps/details?id=com.test.goldmine",
    "description": "A test app that qualifies as a goldmine.",
    "installs": "500,000+",
    "realInstalls": 523_000,
    "free": True,
    "currency": "USD",
    "price": 0,
    "containsAds": True,
    "contentRating": "Everyone",
    "released": "Jan 1, 2020",
    "updated": 1700000000,
    "version": "1.2.3",
    "histogram": [5000, 3000, 2000, 1000, 1000],
}

FAKE_NORMAL_APP = {
    "appId": "com.test.normal",
    "title": "Normal App",
    "developer": "Normal Dev",
    "icon": "https://example.com/normal.png",
    "score": 4.5,
    "minInstalls": 1_000_000,
    "reviews": 80_000,
    "genre": "Productivity",
    "url": "https://play.google.com/store/apps/details?id=com.test.normal",
    "description": "A normal well-rated app.",
    "installs": "1,000,000+",
    "realInstalls": 1_200_000,
    "free": True,
    "currency": "USD",
    "price": 0,
    "containsAds": False,
    "contentRating": "Everyone",
    "released": "Mar 15, 2021",
    "updated": 1700000000,
    "version": "3.0.0",
    "histogram": [100, 200, 500, 2000, 77200],
}

FAKE_REVIEW = {
    "reviewId": "rev-001",
    "userName": "Angry User",
    "userImage": "https://example.com/avatar.png",
    "score": 1,
    "content": "This app crashes every time I open it. Terrible!",
    "thumbsUpCount": 42,
    "at": "2024-12-01",
    "replyContent": None,
    "reviewCreatedVersion": "1.2.3",
}

FAKE_GOOD_REVIEW = {
    "reviewId": "rev-002",
    "userName": "Happy User",
    "userImage": "",
    "score": 5,
    "content": "Love this app!",
    "thumbsUpCount": 10,
    "at": "2024-12-15",
    "replyContent": None,
    "reviewCreatedVersion": "1.2.3",
}

SEARCH_RESULTS = [FAKE_APP_RAW, FAKE_NORMAL_APP]


def _mock_detail(app_id, **kwargs):
    """Return matching fake detail data."""
    if app_id == "com.test.goldmine":
        return FAKE_APP_RAW
    if app_id == "com.test.normal":
        return FAKE_NORMAL_APP
    return None


class TestHomeToSearchFlow:
    """Home → search form → results page."""

    def test_home_has_search_form(self, client):
        resp = client.get("/")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert 'name="q"' in html
        assert "/search" in html

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_search_returns_results(self, mock_detail, mock_search, client):
        resp = client.get("/search?q=test")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "Test Goldmine App" in html
        assert "Normal App" in html

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_goldmine_badge_appears(self, mock_detail, mock_search, client):
        resp = client.get("/search?q=test")
        html = resp.data.decode()
        assert "goldmine" in html.lower()

    def test_empty_search_shows_empty(self, client):
        resp = client.get("/search?q=")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "0" in html or "no results" in html.lower() or "apps" in html.lower()


class TestSearchToDetailFlow:
    """Results grid → click app → detail page."""

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_result_links_to_detail(self, mock_detail, mock_search, client):
        resp = client.get("/search?q=test")
        html = resp.data.decode()
        assert "/app/com.test.goldmine" in html

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([FAKE_REVIEW, FAKE_GOOD_REVIEW], None),
    )
    def test_detail_shows_app_info(self, mock_reviews, mock_detail, client):
        resp = client.get("/app/com.test.goldmine?from_search=test")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "Test Goldmine App" in html
        assert "Test Dev" in html

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([FAKE_REVIEW, FAKE_GOOD_REVIEW], None),
    )
    def test_detail_shows_goldmine_banner(self, mock_reviews, mock_detail, client):
        resp = client.get("/app/com.test.goldmine")
        html = resp.data.decode()
        assert "Goldmine Detected" in html

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=(
            [FAKE_REVIEW],
            None,
        ),  # API with filter_score_with=[1,2] returns only negatives
    )
    def test_detail_shows_negative_reviews_only(
        self, mock_reviews, mock_detail, client
    ):
        resp = client.get("/app/com.test.goldmine")
        html = resp.data.decode()
        # Negative reviews should be displayed
        assert "Angry User" in html
        assert "crashes every time" in html
        # Good reviews (score > 2) are filtered by the API via filter_score_with=[1,2]
        assert "Happy User" not in html

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([FAKE_REVIEW], None),
    )
    def test_back_link_preserves_search(self, mock_reviews, mock_detail, client):
        resp = client.get("/app/com.test.goldmine?from_search=alarm+clock")
        html = resp.data.decode()
        assert "search?q=alarm+clock" in html or "search?q=alarm%20clock" in html


class TestDetailToNonexistent:
    """Detail page for invalid app ID."""

    @patch("src.core.network.scraper_client.gplay_app", return_value=None)
    def test_invalid_app_shows_error(self, mock_detail, client):
        resp = client.get("/app/nonexistent.app.id")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "not found" in html.lower() or "error" in html.lower()


class TestAPIEndpoints:
    """API JSON endpoints for AJAX."""

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_api_search_json_structure(self, mock_detail, mock_search, client):
        resp = client.get("/api/search?q=test")
        assert resp.status_code == 200
        data = resp.get_json()
        assert "apps" in data
        assert "total" in data
        assert "has_more" in data
        assert "goldmine_count" in data
        assert data["total"] == 2
        assert data["goldmine_count"] == 1

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_api_search_goldmine_flag(self, mock_detail, mock_search, client):
        resp = client.get("/api/search?q=test")
        data = resp.get_json()
        apps = data["apps"]
        goldmine_app = next(a for a in apps if a["app_id"] == "com.test.goldmine")
        normal_app = next(a for a in apps if a["app_id"] == "com.test.normal")
        assert goldmine_app["is_goldmine"] is True
        assert normal_app["is_goldmine"] is False

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([FAKE_REVIEW], None),
    )
    def test_api_reviews_json(self, mock_reviews, mock_detail, client):
        resp = client.get("/api/app/com.test.goldmine/reviews")
        assert resp.status_code == 200
        data = resp.get_json()
        assert "reviews" in data
        assert "page" in data
        assert "has_more" in data
        # Service makes 2 calls (1-star and 2-star), each returns FAKE_REVIEW
        assert len(data["reviews"]) == 2
        assert data["reviews"][0]["username"] == "Angry User"

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([FAKE_REVIEW], None),
    )
    @patch(
        "src.core.network.ai_client.generate_summary",
        return_value={
            "summary": "Users complain about crashes.",
            "pain_points": ["crashes"],
        },
    )
    def test_api_summary_json(self, mock_ai, mock_reviews, mock_detail, client):
        resp = client.get("/api/app/com.test.goldmine/summary")
        assert resp.status_code == 200
        data = resp.get_json()
        assert "summary" in data
        assert "pain_points" in data

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_api_export_csv(self, mock_detail, mock_search, client):
        resp = client.get("/api/export?q=test")
        assert resp.status_code == 200
        assert "text/csv" in resp.content_type
        csv_text = resp.data.decode()
        assert "com.test.goldmine" in csv_text
        assert "com.test.normal" in csv_text

    def test_api_export_no_keyword_400(self, client):
        resp = client.get("/api/export")
        assert resp.status_code == 400


class TestNavigationLinks:
    """Verify cross-screen navigation links are correct."""

    def test_home_logo_exists(self, client):
        resp = client.get("/")
        html = resp.data.decode()
        assert 'href="/"' in html

    @patch("src.core.network.scraper_client.search", return_value=SEARCH_RESULTS)
    @patch("src.core.network.scraper_client.gplay_app", side_effect=_mock_detail)
    def test_search_has_home_link(self, mock_detail, mock_search, client):
        resp = client.get("/search?q=test")
        html = resp.data.decode()
        assert 'href="/"' in html

    @patch("src.core.network.scraper_client.gplay_app", return_value=FAKE_APP_RAW)
    @patch(
        "src.core.network.scraper_client.gplay_reviews",
        return_value=([], None),
    )
    def test_detail_has_back_and_home(self, mock_reviews, mock_detail, client):
        resp = client.get("/app/com.test.goldmine?from_search=tools")
        html = resp.data.decode()
        assert "Back to Search Results" in html
        assert 'href="/"' in html or "diamond" in html
