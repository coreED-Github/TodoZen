"""Unit tests for value objects."""

from src.domain.value_objects import TodoStatus


class TestTodoStatus:
    """Tests for TodoStatus enum."""

    def test_status_values(self) -> None:
        """Test that status enum has correct values."""
        assert TodoStatus.PENDING.value == "pending"
        assert TodoStatus.COMPLETED.value == "completed"

    def test_status_string_representation(self) -> None:
        """Test that status can be represented as string."""
        pending = TodoStatus.PENDING
        completed = TodoStatus.COMPLETED

        assert str(pending.value) == "pending"
        assert str(completed.value) == "completed"

    def test_status_equality(self) -> None:
        """Test status equality comparisons."""
        assert TodoStatus.PENDING == TodoStatus.PENDING
        assert TodoStatus.COMPLETED == TodoStatus.COMPLETED
        assert TodoStatus.PENDING != TodoStatus.COMPLETED
