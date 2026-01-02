"""Integration tests for CLI shortcuts."""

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
    HelpCommand,
    ListCommand,
    UpdateCommand,
)
from src.cli.parser import CommandParser
from src.cli.renderer import Renderer
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository


class TestShortcuts:
    """Tests for keyboard shortcuts (numbers and letter aliases)."""

    @pytest.fixture
    def setup(self) -> tuple:
        """Set up test environment with parser."""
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
        help_cmd = HelpCommand(renderer)

        # Parser
        parser = CommandParser(add_cmd, list_cmd, complete_cmd, update_cmd, delete_cmd, help_cmd, renderer)

        return repository, parser, renderer

    def test_number_shortcut_add(self, setup: tuple, capsys) -> None:
        """Test that '1' works as shortcut for 'add'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("1 Test task")
        captured = capsys.readouterr()

        assert "✓ Added todo #1: Test task" in captured.out

    def test_number_shortcut_list(self, setup: tuple, capsys) -> None:
        """Test that '2' works as shortcut for 'list'."""
        repository, parser, renderer = setup

        # Add a todo first
        parser.parse_and_execute("1 Test task")
        capsys.readouterr()

        # Test list shortcut
        parser.parse_and_execute("2")
        captured = capsys.readouterr()

        assert "📋 Your Todos:" in captured.out
        assert "Test task" in captured.out

    def test_number_shortcut_update(self, setup: tuple, capsys) -> None:
        """Test that '3' works as shortcut for 'update'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("1 Original description")
        capsys.readouterr()

        parser.parse_and_execute("3 1 New description")
        captured = capsys.readouterr()

        assert "✓ Updated todo #1" in captured.out

    def test_number_shortcut_complete(self, setup: tuple, capsys) -> None:
        """Test that '4' works as shortcut for 'complete'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("1 Task to complete")
        capsys.readouterr()

        parser.parse_and_execute("4 1")
        captured = capsys.readouterr()

        assert "✓ Marked todo #1 as completed" in captured.out

    def test_number_shortcut_delete(self, setup: tuple, capsys) -> None:
        """Test that '5' works as shortcut for 'delete'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("1 Task to delete")
        capsys.readouterr()

        parser.parse_and_execute("5 1")
        captured = capsys.readouterr()

        assert "✓ Deleted todo #1" in captured.out

    def test_letter_alias_add(self, setup: tuple, capsys) -> None:
        """Test that 'a' works as alias for 'add'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("a Test with letter alias")
        captured = capsys.readouterr()

        assert "✓ Added todo #1: Test with letter alias" in captured.out

    def test_letter_alias_list(self, setup: tuple, capsys) -> None:
        """Test that 'l' works as alias for 'list'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("a Test task")
        capsys.readouterr()

        parser.parse_and_execute("l")
        captured = capsys.readouterr()

        assert "📋 Your Todos:" in captured.out

    def test_letter_alias_update(self, setup: tuple, capsys) -> None:
        """Test that 'u' works as alias for 'update'."""
        repository, parser, renderer = setup

        parser.parse_and_execute("a Original")
        capsys.readouterr()

        parser.parse_and_execute("u 1 Updated via letter alias")
        captured = capsys.readouterr()

        assert "✓ Updated todo #1" in captured.out

    def test_full_commands_still_work(self, setup: tuple, capsys) -> None:
        """Test that original full commands still work."""
        repository, parser, renderer = setup

        # Use full commands
        parser.parse_and_execute("add Full command")
        parser.parse_and_execute("list")
        parser.parse_and_execute("complete 1")
        parser.parse_and_execute("delete 1")

        captured = capsys.readouterr()

        assert "✓ Added todo #1" in captured.out
        assert "✓ Marked todo #1 as completed" in captured.out
        assert "✓ Deleted todo #1" in captured.out

    def test_help_shows_shortcuts(self, setup: tuple, capsys) -> None:
        """Test that help text displays shortcuts."""
        repository, parser, renderer = setup

        parser.parse_and_execute("help")
        captured = capsys.readouterr()

        assert "[shortcuts: 1, a]" in captured.out
        assert "[shortcuts: 2, l]" in captured.out
        assert "[shortcut: 0]" in captured.out
        assert "💡 Pro tip" in captured.out
