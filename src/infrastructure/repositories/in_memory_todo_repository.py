"""In-memory todo repository implementation."""

from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoId


class InMemoryTodoRepository:
    """
    In-memory dict-based implementation of TodoRepository.

    Phase I: Stores todos in Python dict.
    Phase II: Will be replaced by SQLModelTodoRepository.
    """

    def __init__(self) -> None:
        self._storage: dict[TodoId, Todo] = {}

    def add(self, todo: Todo) -> Todo:
        """Store todo in memory and return it."""
        self._storage[todo.id] = todo
        return todo

    def get_by_id(self, todo_id: TodoId) -> Todo | None:
        """Retrieve todo by ID, return None if not found."""
        return self._storage.get(todo_id)

    def list_all(self) -> list[Todo]:
        """Return all todos sorted by creation time (oldest first)."""
        return sorted(self._storage.values(), key=lambda t: t.created_at)

    def update(self, todo: Todo) -> Todo:
        """Update existing todo or raise error if not found."""
        if todo.id not in self._storage:
            raise TodoNotFoundError(todo.id)
        self._storage[todo.id] = todo
        return todo

    def delete(self, todo_id: TodoId) -> bool:
        """Delete todo by ID, return True if deleted, False if not found."""
        if todo_id in self._storage:
            del self._storage[todo_id]
            return True
        return False
