"""UpdateTodo use case."""

from src.application.interfaces import TodoRepository
from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoId


class UpdateTodo:
    """Use case for updating a todo's description."""

    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    def execute(self, todo_id: TodoId, new_description: str) -> Todo:
        """
        Update a todo's description.

        Args:
            todo_id: ID of the todo to update
            new_description: New description text

        Returns:
            The updated Todo entity

        Raises:
            TodoNotFoundError: If todo with given ID does not exist
            ValidationError: If new_description is invalid
        """
        todo = self.repository.get_by_id(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)

        updated_todo = todo.update_description(new_description)
        return self.repository.update(updated_todo)
