"""AddTodo use case."""

from src.application.interfaces import TodoRepository
from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus


class AddTodo:
    """Use case for adding a new todo."""

    def __init__(self, repository: TodoRepository) -> None:
        self.repository = repository

    def execute(self, description: str) -> Todo:
        """
        Add a new todo with the given description.

        Args:
            description: Text description for the new todo

        Returns:
            The created Todo entity

        Raises:
            ValidationError: If description is invalid (empty, too long, etc.)
        """
        # Generate next ID (repository-based for now, DB auto-increment in Phase II)
        all_todos = self.repository.list_all()
        next_id = max((t.id for t in all_todos), default=0) + 1

        # Create domain entity (Pydantic validation happens here)
        new_todo = Todo(id=next_id, description=description, status=TodoStatus.PENDING)

        # Persist via repository
        return self.repository.add(new_todo)
