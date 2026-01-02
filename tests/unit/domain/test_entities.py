"""Unit tests for domain entities."""

import pytest
from datetime import datetime
from pydantic import ValidationError

from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus


class TestTodoEntity:
    """Tests for Todo entity."""

    def test_todo_creation(self) -> None:
        """Test creating a new todo with valid data."""
        todo = Todo(id=1, description="Test task")

        assert todo.id == 1
        assert todo.description == "Test task"
        assert todo.status == TodoStatus.PENDING
        assert isinstance(todo.created_at, datetime)

    def test_todo_default_status_pending(self) -> None:
        """Test that new todos default to PENDING status."""
        todo = Todo(id=1, description="New task")

        assert todo.status == TodoStatus.PENDING

    def test_todo_timestamp(self) -> None:
        """Test that todo has a created_at timestamp."""
        todo = Todo(id=1, description="Task")

        assert todo.created_at is not None
        assert isinstance(todo.created_at, datetime)

    def test_empty_description_raises_error(self) -> None:
        """Test that empty description raises validation error."""
        with pytest.raises(ValidationError) as exc_info:
            Todo(id=1, description="")

        assert "Description cannot be empty" in str(exc_info.value)

    def test_whitespace_description_trimmed(self) -> None:
        """Test that whitespace is trimmed from description."""
        todo = Todo(id=1, description="  Test task  ")

        assert todo.description == "Test task"

    def test_whitespace_only_description_raises_error(self) -> None:
        """Test that whitespace-only description raises error."""
        with pytest.raises(ValidationError) as exc_info:
            Todo(id=1, description="   ")

        assert "Description cannot be empty" in str(exc_info.value)

    def test_mark_completed_changes_status(self) -> None:
        """Test marking a todo as completed changes its status."""
        todo = Todo(id=1, description="Task")
        completed = todo.mark_completed()

        assert completed.status == TodoStatus.COMPLETED
        assert completed.id == todo.id
        assert completed.description == todo.description

    def test_mark_completed_idempotent(self) -> None:
        """Test marking already-completed todo as completed is idempotent."""
        todo = Todo(id=1, description="Task", status=TodoStatus.COMPLETED)
        still_completed = todo.mark_completed()

        assert still_completed.status == TodoStatus.COMPLETED

    def test_update_description_success(self) -> None:
        """Test updating todo description."""
        todo = Todo(id=1, description="Old description")
        updated = todo.update_description("New description")

        assert updated.description == "New description"
        assert updated.id == todo.id
        assert updated.status == todo.status

    def test_update_empty_description_error(self) -> None:
        """Test updating with empty description raises error."""
        todo = Todo(id=1, description="Original")

        with pytest.raises(ValidationError):
            todo.update_description("")
