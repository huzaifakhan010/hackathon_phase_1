"""
Unit tests for the validators module.
"""
import pytest
from src.lib.validators import (
    validate_priority, validate_tag, validate_tags, 
    validate_title, validate_description, validate_datetime
)


class TestValidators:
    """Test cases for validation functions."""

    def test_validate_priority_valid(self):
        """Test validating valid priorities."""
        assert validate_priority("high")
        assert validate_priority("medium")
        assert validate_priority("low")
        assert validate_priority("HIGH")  # Case insensitive
        assert validate_priority("Medium")  # Case insensitive

    def test_validate_priority_invalid(self):
        """Test validating invalid priorities."""
        assert not validate_priority("invalid")
        assert not validate_priority("top")
        assert not validate_priority("")
        assert not validate_priority(None)
        assert not validate_priority(123)

    def test_validate_tag_valid(self):
        """Test validating valid tags."""
        assert validate_tag("work")
        assert validate_tag("home-project")
        assert validate_tag("personal_important")
        assert validate_tag("tag123")
        assert validate_tag("A")  # Single character
        assert validate_tag("a" * 50)  # Max length

    def test_validate_tag_invalid(self):
        """Test validating invalid tags."""
        assert not validate_tag("a" * 51)  # Too long
        assert not validate_tag("")  # Empty
        assert not validate_tag("tag with spaces")
        assert not validate_tag("tag.with.dots")
        assert not validate_tag("tag/with/slashes")
        assert not validate_tag("tag@symbol")
        assert not validate_tag(None)
        assert not validate_tag(123)

    def test_validate_tags_valid(self):
        """Test validating valid tag lists."""
        assert validate_tags(["work", "urgent"])
        assert validate_tags([])  # Empty list is valid
        assert validate_tags(["single-tag"])

    def test_validate_tags_invalid(self):
        """Test validating invalid tag lists."""
        assert not validate_tags(["valid", "invalid tag"])  # Contains invalid tag
        assert not validate_tags(["duplicate", "duplicate"])  # Duplicate tags
        assert not validate_tags("not-a-list")  # Not a list
        assert not validate_tags(None)

    def test_validate_title_valid(self):
        """Test validating valid titles."""
        assert validate_title("Valid title")
        assert validate_title("A")  # Minimum length
        assert validate_title("Title with numbers 123")

    def test_validate_title_invalid(self):
        """Test validating invalid titles."""
        assert not validate_title("")  # Empty
        assert not validate_title("   ")  # Only whitespace
        assert not validate_title(None)
        assert not validate_title(123)

    def test_validate_description_valid(self):
        """Test validating valid descriptions."""
        assert validate_description("Valid description")
        assert validate_description("")  # Empty is valid (optional)
        assert validate_description("   ")  # Whitespace is valid
        assert validate_description(None)  # None is valid (optional)
        assert validate_description("Description with numbers 123")

    def test_validate_description_invalid(self):
        """Test validating invalid descriptions."""
        assert not validate_description(123)  # Non-string

    def test_validate_datetime_valid(self):
        """Test validating valid datetime strings."""
        assert validate_datetime("2023-01-01T10:00:00")
        assert validate_datetime("2023-12-31T23:59:59")
        assert validate_datetime("2023-06-15T12:30:45+00:00")

    def test_validate_datetime_invalid(self):
        """Test validating invalid datetime strings."""
        assert not validate_datetime("invalid-date")
        assert not validate_datetime("2023-13-01")  # Invalid month
        assert not validate_datetime("2023-01-32")  # Invalid day
        assert not validate_datetime("not-a-datetime")
        assert not validate_datetime("")
        assert not validate_datetime(None)
        assert not validate_datetime(123)