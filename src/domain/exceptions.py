"""Domain exceptions."""

from src.domain.value_objects import TodoId


class TodoNotFoundError(Exception):
    """Raised when a todo with the specified ID does not exist."""

    def __init__(self, todo_id: TodoId) -> None:
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class InvalidTodoDescriptionError(ValueError):
    """Raised when todo description is invalid (empty, too long, etc.)."""

    def __init__(self, description: str, reason: str) -> None:
        self.description = description
        self.reason = reason
        super().__init__(f"Invalid description '{description}': {reason}")
