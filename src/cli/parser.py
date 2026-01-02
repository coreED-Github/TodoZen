"""Command parser for CLI."""

from typing import Any

from src.cli.commands import (
    AddCommand,
    CompleteCommand,
    DeleteCommand,
    HelpCommand,
    ListCommand,
    UpdateCommand,
)
from src.cli.renderer import Renderer


class CommandParser:
    """Parses user input and routes to appropriate commands."""

    def __init__(
        self,
        add_cmd: AddCommand,
        list_cmd: ListCommand,
        complete_cmd: CompleteCommand,
        update_cmd: UpdateCommand,
        delete_cmd: DeleteCommand,
        help_cmd: HelpCommand,
        renderer: Renderer,
    ) -> None:
        self.add_cmd = add_cmd
        self.list_cmd = list_cmd
        self.complete_cmd = complete_cmd
        self.update_cmd = update_cmd
        self.delete_cmd = delete_cmd
        self.help_cmd = help_cmd
        self.renderer = renderer

    def parse_and_execute(self, user_input: str) -> None:
        """
        Parse user input and execute the appropriate command.

        Supports full commands, number shortcuts, and letter aliases:
        - Numbers: 1=add, 2=list, 3=update, 4=complete, 5=delete, 0=exit
        - Letters: a=add, l=list, u=update

        Args:
            user_input: Raw string input from user
        """
        parts = user_input.strip().split(maxsplit=1)
        if not parts:
            return

        command = parts[0].lower()

        # Map shortcuts to full commands
        shortcuts = {
            "1": "add",
            "2": "list",
            "3": "update",
            "4": "complete",
            "5": "delete",
            "0": "exit",
            "a": "add",
            "l": "list",
            "u": "update",
        }

        # Expand shortcut if used
        if command in shortcuts:
            command = shortcuts[command]

        if command == "add":
            if len(parts) < 2:
                self.renderer.print_error("Usage: add <description>")
                return
            self.add_cmd.execute(parts[1])

        elif command == "list":
            self.list_cmd.execute()

        elif command == "complete":
            if len(parts) < 2:
                self.renderer.print_error("Usage: complete <id>")
                return
            self.complete_cmd.execute(parts[1])

        elif command == "update":
            if len(parts) < 2:
                self.renderer.print_error("Usage: update <id> <description>")
                return
            # Split ID and description
            update_parts = parts[1].split(maxsplit=1)
            if len(update_parts) < 2:
                self.renderer.print_error("Usage: update <id> <description>")
                return
            self.update_cmd.execute(update_parts[0], update_parts[1])

        elif command == "delete":
            if len(parts) < 2:
                self.renderer.print_error("Usage: delete <id>")
                return
            self.delete_cmd.execute(parts[1])

        elif command == "help":
            self.help_cmd.execute()

        elif command == "exit":
            # Handle exit via shortcut (0)
            # Note: This won't actually exit here, but we signal it
            # The main loop handles the actual exit
            pass

        else:
            self.renderer.print_error(f"Unknown command: {command}. Type 'help' for available commands.")
