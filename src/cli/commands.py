"""CLI commands."""

from pydantic import ValidationError

from src.application.use_cases.add_todo import AddTodo
from src.application.use_cases.complete_todo import CompleteTodo
from src.application.use_cases.delete_todo import DeleteTodo
from src.application.use_cases.list_todos import ListTodos
from src.application.use_cases.update_todo import UpdateTodo
from src.cli.renderer import Renderer
from src.cli.validators import validate_description, validate_id
from src.domain.exceptions import TodoNotFoundError


class AddCommand:
    """Command to add a new todo."""

    def __init__(self, use_case: AddTodo, renderer: Renderer) -> None:
        self.use_case = use_case
        self.renderer = renderer

    def execute(self, description: str) -> None:
        """Execute add command."""
        try:
            cleaned_desc = validate_description(description)
            todo = self.use_case.execute(cleaned_desc)
            self.renderer.print_success(f"Added todo #{todo.id}: {todo.description}")
        except (ValueError, ValidationError) as e:
            self.renderer.print_error(f"Error: {e}")


class ListCommand:
    """Command to list all todos."""

    def __init__(self, use_case: ListTodos, renderer: Renderer) -> None:
        self.use_case = use_case
        self.renderer = renderer

    def execute(self) -> None:
        """Execute list command."""
        todos = self.use_case.execute()
        self.renderer.print_todos(todos)


class CompleteCommand:
    """Command to mark a todo as complete."""

    def __init__(self, use_case: CompleteTodo, renderer: Renderer) -> None:
        self.use_case = use_case
        self.renderer = renderer

    def execute(self, id_str: str) -> None:
        """Execute complete command."""
        try:
            todo_id = validate_id(id_str)
            todo = self.use_case.execute(todo_id)
            self.renderer.print_success(f"Marked todo #{todo.id} as completed")
        except ValueError as e:
            self.renderer.print_error(f"Error: {e}")
        except TodoNotFoundError as e:
            self.renderer.print_error(str(e))


class UpdateCommand:
    """Command to update a todo's description."""

    def __init__(self, use_case: UpdateTodo, renderer: Renderer) -> None:
        self.use_case = use_case
        self.renderer = renderer

    def execute(self, id_str: str, new_description: str) -> None:
        """Execute update command."""
        try:
            todo_id = validate_id(id_str)
            cleaned_desc = validate_description(new_description)
            todo = self.use_case.execute(todo_id, cleaned_desc)
            self.renderer.print_success(f"Updated todo #{todo.id}")
        except ValueError as e:
            self.renderer.print_error(f"Error: {e}")
        except (TodoNotFoundError, ValidationError) as e:
            self.renderer.print_error(str(e))


class DeleteCommand:
    """Command to delete a todo."""

    def __init__(self, use_case: DeleteTodo, renderer: Renderer) -> None:
        self.use_case = use_case
        self.renderer = renderer

    def execute(self, id_str: str) -> None:
        """Execute delete command."""
        try:
            todo_id = validate_id(id_str)
            self.use_case.execute(todo_id)
            self.renderer.print_success(f"Deleted todo #{todo_id}")
        except ValueError as e:
            self.renderer.print_error(f"Error: {e}")
        except TodoNotFoundError as e:
            self.renderer.print_error(str(e))


class HelpCommand:
    """Command to show help text."""

    def __init__(self, renderer: Renderer) -> None:
        self.renderer = renderer

    def execute(self) -> None:
        """Execute help command."""
        self.renderer.print_help()
