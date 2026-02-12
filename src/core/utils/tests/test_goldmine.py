"""Unit tests for goldmine detection logic."""

from src.core.utils.goldmine import is_goldmine


class TestIsGoldmine:
    def test_goldmine_dict(self):
        assert is_goldmine({"score": 2.5, "minInstalls": 500_000}) is True

    def test_not_goldmine_high_rating(self):
        assert is_goldmine({"score": 4.0, "minInstalls": 500_000}) is False

    def test_not_goldmine_low_installs(self):
        assert is_goldmine({"score": 2.0, "minInstalls": 50_000}) is False

    def test_boundary_rating(self):
        assert is_goldmine({"score": 3.5, "minInstalls": 100_000}) is False

    def test_boundary_installs(self):
        assert is_goldmine({"score": 3.4, "minInstalls": 100_000}) is True
