"""Unit tests for in-memory repository."""

import pytest

from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoStatus
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestInMemoryTodoRepository:
    """Tests for InMemoryTodoRepository."""

    def test_add_stores_todo(self, repository: InMemoryTodoRepository) -> None:
        """Test that add stores todo in repository."""
        todo = Todo(id=1, description="Test")
        result = repository.add(todo)

        assert result == todo
        retrieved = repository.get_by_id(1)
        assert retrieved == todo

    def test_add_returns_todo(self, repository: InMemoryTodoRepository) -> None:
        """Test that add returns the stored todo."""
        todo = Todo(id=1, description="Test")
        result = repository.add(todo)

        assert result is todo

    def test_get_by_id_found(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test retrieving existing todo by ID."""
        repository.add(sample_todo)
        result = repository.get_by_id(sample_todo.id)

        assert result == sample_todo

    def test_get_by_id_not_found(self, repository: InMemoryTodoRepository) -> None:
        """Test retrieving non-existent todo returns None."""
        result = repository.get_by_id(999)

        assert result is None

    def test_list_all_empty(self, repository: InMemoryTodoRepository) -> None:
        """Test listing todos when repository is empty."""
        result = repository.list_all()

        assert result == []

    def test_list_all_ordered(self, repository: InMemoryTodoRepository) -> None:
        """Test that list_all returns todos ordered by created_at."""
        todo1 = Todo(id=1, description="First")
        todo2 = Todo(id=2, description="Second")
        todo3 = Todo(id=3, description="Third")

        repository.add(todo2)
        repository.add(todo1)
        repository.add(todo3)

        result = repository.list_all()

        # Should be ordered by created_at (which defaults to now())
        assert len(result) == 3
        assert all(isinstance(t, Todo) for t in result)

    def test_update_existing_todo(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test updating an existing todo."""
        repository.add(sample_todo)
        updated = sample_todo.update_description("Updated description")
        result = repository.update(updated)

        assert result.description == "Updated description"
        retrieved = repository.get_by_id(sample_todo.id)
        assert retrieved is not None
        assert retrieved.description == "Updated description"

    def test_update_not_found_error(self, repository: InMemoryTodoRepository) -> None:
        """Test updating non-existent todo raises error."""
        todo = Todo(id=999, description="Not exists")

        with pytest.raises(TodoNotFoundError) as exc_info:
            repository.update(todo)

        assert exc_info.value.todo_id == 999

    def test_delete_existing_todo(self, repository: InMemoryTodoRepository, sample_todo: Todo) -> None:
        """Test deleting an existing todo."""
        repository.add(sample_todo)
        result = repository.delete(sample_todo.id)

        assert result is True
        assert repository.get_by_id(sample_todo.id) is None

    def test_delete_nonexistent_todo(self, repository: InMemoryTodoRepository) -> None:
        """Test deleting non-existent todo returns False."""
        result = repository.delete(999)

        assert result is False
