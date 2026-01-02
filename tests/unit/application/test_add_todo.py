"""Unit tests for AddTodo use case."""

import pytest
from pydantic import ValidationError

from src.application.use_cases.add_todo import AddTodo
from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestAddTodo:
    """Tests for AddTodo use case."""

    def test_add_todo_generates_id(self, repository: InMemoryTodoRepository) -> None:
        """Test that AddTodo generates sequential IDs."""
        use_case = AddTodo(repository)

        todo1 = use_case.execute("First task")
        todo2 = use_case.execute("Second task")

        assert todo1.id == 1
        assert todo2.id == 2

    def test_add_todo_calls_repository(self, repository: InMemoryTodoRepository) -> None:
        """Test that AddTodo stores todo in repository."""
        use_case = AddTodo(repository)

        todo = use_case.execute("Test task")

        retrieved = repository.get_by_id(todo.id)
        assert retrieved is not None
        assert retrieved.description == "Test task"

    def test_add_todo_validation_error(self, repository: InMemoryTodoRepository) -> None:
        """Test that AddTodo raises error for invalid description."""
        use_case = AddTodo(repository)

        with pytest.raises(ValidationError):
            use_case.execute("")

    def test_add_todo_sets_pending_status(self, repository: InMemoryTodoRepository) -> None:
        """Test that new todos have PENDING status."""
        use_case = AddTodo(repository)

        todo = use_case.execute("New task")

        assert todo.status == TodoStatus.PENDING

    def test_add_todo_trims_whitespace(self, repository: InMemoryTodoRepository) -> None:
        """Test that description whitespace is trimmed."""
        use_case = AddTodo(repository)

        todo = use_case.execute("  Task with spaces  ")

        assert todo.description == "Task with spaces"
