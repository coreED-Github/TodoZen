"""ListTodos use case."""

from src.application.interfaces import TodoRepository
from src.domain.entities import Todo


class ListTodos:
    """Use case for listing all todos."""

    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    def execute(self) -> list[Todo]:
        """
        List all todos ordered by creation time.

        Returns:
            List of all todos (empty list if none exist)
        """
        return self.repository.list_all()
