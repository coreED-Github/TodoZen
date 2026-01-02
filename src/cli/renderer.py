"""Output rendering for CLI."""

from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus


class Renderer:
    """Handles formatting and printing output to the console."""

    def print_todos(self, todos: list[Todo]) -> None:
        """Print list of todos with formatted output."""
        if not todos:
            print("No todos found.")
            return

        print("\n📋 Your Todos:\n")
        for todo in todos:
            status_icon = "✓" if todo.status == TodoStatus.COMPLETED else "○"
            print(f"  {status_icon} #{todo.id}: {todo.description} [{todo.status.value}]")
        print()

    def print_success(self, message: str) -> None:
        """Print success message."""
        print(f"✓ {message}")

    def print_error(self, message: str) -> None:
        """Print error message."""
        print(f"✗ {message}")

    def print_help(self) -> None:
        """Print help text with available commands."""
        help_text = """
Available commands:
  add <description>     - Add a new todo           [shortcuts: 1, a]
  list                  - List all todos           [shortcuts: 2, l]
  update <id> <desc>    - Update todo description  [shortcuts: 3, u]
  complete <id>         - Mark todo as complete    [shortcut: 4]
  delete <id>           - Delete a todo            [shortcut: 5]
  help                  - Show this help
  exit                  - Exit application         [shortcut: 0]

💡 Pro tip: Use number shortcuts (1-5, 0) or letter aliases (a/l/u) for faster input!
        """
        print(help_text.strip())
