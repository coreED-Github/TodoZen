"""Integration tests for CLI commands."""

import pytest

from src.application.use_cases.add_todo import AddTodo
from src.application.use_cases.complete_todo import CompleteTodo
from src.application.use_cases.delete_todo import DeleteTodo
from src.application.use_cases.list_todos import ListTodos
from src.application.use_cases.update_todo import UpdateTodo
from src.cli.commands import (
    AddCommand,
    CompleteCommand,
    DeleteCommand,
    ListCommand,
    UpdateCommand,
)
from src.cli.renderer import Renderer
from src.domain.exceptions import TodoNotFoundError
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestCLICommands:
    """Integration tests for CLI commands end-to-end."""

    @pytest.fixture
    def setup(self) -> tuple:
        """Set up test environment with all components."""
        repository = InMemoryTodoRepository()
        renderer = Renderer()

        # Use cases
        add_todo = AddTodo(repository)
        list_todos = ListTodos(repository)
        complete_todo = CompleteTodo(repository)
        update_todo = UpdateTodo(repository)
        delete_todo = DeleteTodo(repository)

        # Commands
        add_cmd = AddCommand(add_todo, renderer)
        list_cmd = ListCommand(list_todos, renderer)
        complete_cmd = CompleteCommand(complete_todo, renderer)
        update_cmd = UpdateCommand(update_todo, renderer)
        delete_cmd = DeleteCommand(delete_todo, renderer)

        return repository, add_cmd, list_cmd, complete_cmd, update_cmd, delete_cmd

    def test_add_command_success(self, setup: tuple, capsys) -> None:
        """Test add command creates todo successfully."""
        _, add_cmd, list_cmd, *_ = setup

        add_cmd.execute("Test task")
        captured = capsys.readouterr()

        assert "✓ Added todo #1: Test task" in captured.out

    def test_add_command_empty_description_error(self, setup: tuple, capsys) -> None:
        """Test add command with empty description shows error."""
        _, add_cmd, *_ = setup

        add_cmd.execute("")
        captured = capsys.readouterr()

        assert "✗ Error:" in captured.out

    def test_list_command_empty(self, setup: tuple, capsys) -> None:
        """Test list command when no todos exist."""
        _, _, list_cmd, *_ = setup

        list_cmd.execute()
        captured = capsys.readouterr()

        assert "No todos found" in captured.out

    def test_list_command_multiple_todos(self, setup: tuple, capsys) -> None:
        """Test list command with multiple todos."""
        _, add_cmd, list_cmd, *_ = setup

        add_cmd.execute("First task")
        add_cmd.execute("Second task")
        add_cmd.execute("Third task")
        capsys.readouterr()  # Clear previous output

        list_cmd.execute()
        captured = capsys.readouterr()

        assert "📋 Your Todos:" in captured.out
        assert "#1: First task" in captured.out
        assert "#2: Second task" in captured.out
        assert "#3: Third task" in captured.out

    def test_complete_command_success(self, setup: tuple, capsys) -> None:
        """Test complete command marks todo as completed."""
        _, add_cmd, list_cmd, complete_cmd, *_ = setup

        add_cmd.execute("Task to complete")
        capsys.readouterr()

        complete_cmd.execute("1")
        captured = capsys.readouterr()

        assert "✓ Marked todo #1 as completed" in captured.out

    def test_complete_command_not_found(self, setup: tuple, capsys) -> None:
        """Test complete command with non-existent ID."""
        *_, complete_cmd, _, _ = setup

        complete_cmd.execute("999")
        captured = capsys.readouterr()

        assert "✗ Todo with ID 999 not found" in captured.out

    def test_update_command_success(self, setup: tuple, capsys) -> None:
        """Test update command updates description."""
        _, add_cmd, list_cmd, _, update_cmd, _ = setup

        add_cmd.execute("Original description")
        capsys.readouterr()

        update_cmd.execute("1", "Updated description")
        captured = capsys.readouterr()

        assert "✓ Updated todo #1" in captured.out

    def test_update_command_not_found(self, setup: tuple, capsys) -> None:
        """Test update command with non-existent ID."""
        *_, update_cmd, _ = setup

        update_cmd.execute("999", "New description")
        captured = capsys.readouterr()

        assert "✗ Todo with ID 999 not found" in captured.out

    def test_delete_command_success(self, setup: tuple, capsys) -> None:
        """Test delete command removes todo."""
        repository, add_cmd, list_cmd, _, _, delete_cmd = setup

        add_cmd.execute("Task to delete")
        capsys.readouterr()

        delete_cmd.execute("1")
        captured = capsys.readouterr()

        assert "✓ Deleted todo #1" in captured.out
        assert repository.get_by_id(1) is None

    def test_delete_command_not_found(self, setup: tuple, capsys) -> None:
        """Test delete command with non-existent ID."""
        *_, delete_cmd = setup

        delete_cmd.execute("999")
        captured = capsys.readouterr()

        assert "✗ Todo with ID 999 not found" in captured.out

    def test_full_workflow(self, setup: tuple, capsys) -> None:
        """Test complete workflow: add, list, complete, update, delete."""
        _, add_cmd, list_cmd, complete_cmd, update_cmd, delete_cmd = setup

        # Add three todos
        add_cmd.execute("Buy groceries")
        add_cmd.execute("Write report")
        add_cmd.execute("Call dentist")
        capsys.readouterr()

        # List todos
        list_cmd.execute()
        captured = capsys.readouterr()
        assert "#1: Buy groceries" in captured.out
        assert "#2: Write report" in captured.out
        assert "#3: Call dentist" in captured.out

        # Complete first todo
        complete_cmd.execute("1")
        capsys.readouterr()

        # Update second todo
        update_cmd.execute("2", "Write quarterly report")
        capsys.readouterr()

        # Delete third todo
        delete_cmd.execute("3")
        capsys.readouterr()

        # List remaining todos
        list_cmd.execute()
        captured = capsys.readouterr()
        assert "#1: Buy groceries" in captured.out
        assert "[completed]" in captured.out
        assert "#2: Write quarterly report" in captured.out
        assert "Call dentist" not in captured.out
