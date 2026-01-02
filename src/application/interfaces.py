"""Repository interface using Protocol (structural subtyping)."""

from typing import Protocol

from src.domain.entities import Todo
from src.domain.value_objects import TodoId


class TodoRepository(Protocol):
    """
    Abstract interface for todo storage operations.

    Phase I: Implemented by InMemoryTodoRepository
    Phase II: Implemented by SQLModelTodoRepository (database)

    All methods should be deterministic and thread-safe (Phase I: single-threaded).
    """

    def add(self, todo: Todo) -> Todo:
        """
        Persist a new todo.

        Args:
            todo: Todo entity to persist

        Returns:
            The persisted todo (may include generated fields)

        Raises:
            ValueError: If todo with same ID already exists
        """
        ...

    def get_by_id(self, todo_id: TodoId) -> Todo | None:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id: Unique identifier of the todo

        Returns:
            Todo if found, None otherwise
        """
        ...

    def list_all(self) -> list[Todo]:
        """
        Retrieve all todos, ordered by creation time (oldest first).

        Returns:
            List of all todos (empty list if none exist)
        """
        ...

    def update(self, todo: Todo) -> Todo:
        """
        Update an existing todo.

        Args:
            todo: Todo entity with updated fields

        Returns:
            The updated todo

        Raises:
            TodoNotFoundError: If todo does not exist
        """
        ...

    def delete(self, todo_id: TodoId) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: Unique identifier of the todo to delete

        Returns:
            True if todo was deleted, False if todo did not exist
        """
        ...
