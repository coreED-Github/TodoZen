"""CompleteTodo use case."""

from src.application.interfaces import TodoRepository
from src.domain.entities import Todo
from src.domain.exceptions import TodoNotFoundError
from src.domain.value_objects import TodoId


class CompleteTodo:
    """Use case for marking a todo as completed."""

    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    def execute(self, todo_id: TodoId) -> Todo:
        """
        Mark a todo as completed.

        Args:
            todo_id: ID of the todo to complete

        Returns:
            The updated Todo entity

        Raises:
            TodoNotFoundError: If todo with given ID does not exist
        """
        todo = self.repository.get_by_id(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)

        completed_todo = todo.mark_completed()
        return self.repository.update(completed_todo)
