"""DeleteTodo use case."""

from src.application.interfaces import TodoRepository
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoId


class DeleteTodo:
    """Use case for deleting a todo."""

    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    def execute(self, todo_id: TodoId) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: ID of the todo to delete

        Returns:
            True if todo was deleted, False if not found

        Raises:
            TodoNotFoundError: If todo with given ID does not exist
        """
        result = self.repository.delete(todo_id)
        if not result:
            raise TodoNotFoundError(todo_id)
        return result
