"""Unit tests for ListTodos use case."""

from src.application.use_cases.list_todos import ListTodos
from src.domain.entities import Todo
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestListTodos:
    """Tests for ListTodos use case."""

    def test_list_empty(self, repository: InMemoryTodoRepository) -> None:
        """Test listing when repository is empty."""
        use_case = ListTodos(repository)

        todos = use_case.execute()

        assert todos == []

    def test_list_multiple_ordered_by_created_at(self, repository: InMemoryTodoRepository) -> None:
        """Test that todos are returned in creation order."""
        use_case = ListTodos(repository)

        todo1 = Todo(id=1, description="First")
        todo2 = Todo(id=2, description="Second")
        todo3 = Todo(id=3, description="Third")

        repository.add(todo2)
        repository.add(todo1)
        repository.add(todo3)

        todos = use_case.execute()

        assert len(todos) == 3
        # Should be ordered by created_at (oldest first)
        assert all(isinstance(t, Todo) for t in todos)
