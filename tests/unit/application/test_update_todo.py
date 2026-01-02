"""Unit tests for UpdateTodo use case."""

import pytest
from pydantic import ValidationError

from src.application.use_cases.update_todo import UpdateTodo
from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestUpdateTodo:
    """Tests for UpdateTodo use case."""

    def test_update_todo_success(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test updating a todo's description."""
        repository.add(sample_todo)
        use_case = UpdateTodo(repository)

        result = use_case.execute(sample_todo.id, "Updated description")

        assert result.description == "Updated description"
        assert result.id == sample_todo.id

    def test_update_todo_not_found(self, repository: InMemoryTodoRepository) -> None:
        """Test updating non-existent todo raises error."""
        use_case = UpdateTodo(repository)

        with pytest.raises(TodoNotFoundError):
            use_case.execute(999, "New description")

    def test_update_todo_validation_error(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test updating with invalid description raises error."""
        repository.add(sample_todo)
        use_case = UpdateTodo(repository)

        with pytest.raises(ValidationError):
            use_case.execute(sample_todo.id, "")
