"""Unit tests for sort logic."""

from src.modules.search.data.search_dto import AppCardDTO
from src.modules.search import sort_results


class TestSortResults:
    def _make_apps(self):
        return [
            AppCardDTO(
                app_id="a", title="A", score=4.0, min_installs=100_000, reviews=50
            ),
            AppCardDTO(
                app_id="b", title="B", score=2.0, min_installs=500_000, reviews=200
            ),
            AppCardDTO(
                app_id="c", title="C", score=3.0, min_installs=200_000, reviews=100
            ),
        ]

    def test_rating_asc(self):
        apps = self._make_apps()
        result = sort_results(apps, "rating_asc")
        assert result[0].app_id == "b"
        assert result[2].app_id == "a"

    def test_rating_desc(self):
        apps = self._make_apps()
        result = sort_results(apps, "rating_desc")
        assert result[0].app_id == "a"

    def test_installs_desc(self):
        apps = self._make_apps()
        result = sort_results(apps, "installs_desc")
        assert result[0].app_id == "b"

    def test_relevance_preserves_order(self):
        apps = self._make_apps()
        result = sort_results(apps, "relevance")
        assert [a.app_id for a in result] == ["a", "b", "c"]
