"""Unit tests for DeleteTodo use case."""

import pytest

from src.application.use_cases.delete_todo import DeleteTodo
from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestDeleteTodo:
    """Tests for DeleteTodo use case."""

    def test_delete_todo_success(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test deleting an existing todo."""
        repository.add(sample_todo)
        use_case = DeleteTodo(repository)

        result = use_case.execute(sample_todo.id)

        assert result is True
        assert repository.get_by_id(sample_todo.id) is None

    def test_delete_todo_not_found(self, repository: InMemoryTodoRepository) -> None:
        """Test deleting non-existent todo raises error."""
        use_case = DeleteTodo(repository)

        with pytest.raises(TodoNotFoundError):
            use_case.execute(999)
