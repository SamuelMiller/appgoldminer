"""Unit tests for CSV export builder."""

from src.modules.search.data.search_dto import AppCardDTO
from src.modules.export import build_csv


class TestBuildCsv:
    def test_csv_has_header(self):
        result = build_csv([])
        content = result.getvalue()
        assert "App ID" in content
        assert "Title" in content
        assert "Goldmine" in content

    def test_csv_includes_app_data(self):
        app = AppCardDTO(
            app_id="com.test.app",
            title="Test App",
            developer="Test Dev",
            score=2.5,
            min_installs=500_000,
            reviews=1000,
            genre="Tools",
            is_goldmine=True,
        )
        result = build_csv([app])
        content = result.getvalue()
        assert "com.test.app" in content
        assert "Test App" in content
        assert "Yes" in content

    def test_csv_multiple_apps(self):
        apps = [
            AppCardDTO(app_id="app1", title="App 1", is_goldmine=True),
            AppCardDTO(app_id="app2", title="App 2", is_goldmine=False),
        ]
        result = build_csv(apps)
        lines = result.getvalue().strip().split("\n")
        assert len(lines) == 3  # header + 2 rows
