"""Unit tests for CompleteTodo use case."""

import pytest

from src.application.use_cases.complete_todo import CompleteTodo
from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoStatus
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestCompleteTodo:
    """Tests for CompleteTodo use case."""

    def test_complete_todo_success(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test completing a pending todo."""
        repository.add(sample_todo)
        use_case = CompleteTodo(repository)

        result = use_case.execute(sample_todo.id)

        assert result.status == TodoStatus.COMPLETED
        assert result.id == sample_todo.id

    def test_complete_todo_not_found_error(self, repository: InMemoryTodoRepository) -> None:
        """Test completing non-existent todo raises error."""
        use_case = CompleteTodo(repository)

        with pytest.raises(TodoNotFoundError) as exc_info:
            use_case.execute(999)

        assert exc_info.value.todo_id == 999
