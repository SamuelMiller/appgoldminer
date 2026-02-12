"""Unit tests for core formatting utilities."""

from src.core.utils.formatting import (
    format_installs,
    format_rating,
    format_review_count,
)


class TestFormatInstalls:
    def test_millions(self):
        assert format_installs(5_000_000) == "5M+"

    def test_millions_decimal(self):
        assert format_installs(1_500_000) == "1.5M+"

    def test_thousands(self):
        assert format_installs(500_000) == "500k+"

    def test_small(self):
        assert format_installs(50) == "50"

    def test_none(self):
        assert format_installs(None) == "N/A"

    def test_billions(self):
        assert format_installs(2_000_000_000) == "2.0B+"


class TestFormatRating:
    def test_normal(self):
        assert format_rating(3.456) == "3.5"

    def test_none(self):
        assert format_rating(None) == "N/A"

    def test_zero(self):
        assert format_rating(0) == "0.0"


class TestFormatReviewCount:
    def test_thousands(self):
        assert format_review_count(15_000) == "15k reviews"

    def test_small(self):
        assert format_review_count(5) == "5 reviews"

    def test_one(self):
        assert format_review_count(1) == "1 review"

    def test_none(self):
        assert format_review_count(None) == "0 reviews"
