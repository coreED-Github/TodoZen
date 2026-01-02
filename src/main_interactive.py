"""Interactive menu-driven entry point for TodoZen Phase I."""

import logging
import sys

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
from src.cli.renderer import Renderer
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository

# ANSI color codes for terminal output
class Colors:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)


def print_main_menu() -> None:
    """Display main menu."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}╔════════════════════════════════════╗{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}  {Colors.BOLD}📋 TodoZen - Phase I{Colors.ENDC}          {Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}╚════════════════════════════════════╝{Colors.ENDC}\n")
    print(f"{Colors.BOLD}What would you like to do?{Colors.ENDC}")
    print(f"  {Colors.GREEN}1.{Colors.ENDC} Let's go! {Colors.CYAN}(Start managing todos){Colors.ENDC}")
    print(f"  {Colors.YELLOW}0.{Colors.ENDC} Exit\n")


def print_action_menu() -> None:
    """Display action menu."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}═══ Todo Actions ═══{Colors.ENDC}")
    print(f"  {Colors.GREEN}1{Colors.ENDC} / {Colors.GREEN}a{Colors.ENDC} → Add todo")
    print(f"  {Colors.CYAN}2{Colors.ENDC} / {Colors.CYAN}l{Colors.ENDC} → List todos")
    print(f"  {Colors.BLUE}3{Colors.ENDC} / {Colors.BLUE}u{Colors.ENDC} → Update todo")
    print(f"  {Colors.YELLOW}4{Colors.ENDC} → Complete todo")
    print(f"  {Colors.RED}5{Colors.ENDC} → Delete todo")
    print(f"  {Colors.BOLD}c{Colors.ENDC} → Continue (return to menu)")
    print(f"  {Colors.YELLOW}0{Colors.ENDC} → Exit\n")


def handle_add_todo(add_cmd: AddCommand) -> None:
    """Handle adding todos interactively."""
    print(f"\n{Colors.BOLD}{Colors.GREEN}➕ Add New Todos{Colors.ENDC}")
    print(f"{Colors.CYAN}Enter descriptions (one per line). Type 'done' when finished.{Colors.ENDC}\n")

    count = 0
    while True:
        try:
            description = input(f"  {Colors.GREEN}►{Colors.ENDC} Todo: ").strip()

            if description.lower() == "done":
                print(f"\n{Colors.GREEN}✓ Added {count} todo(s){Colors.ENDC}")
                break

            if not description:
                print(f"{Colors.YELLOW}⚠ Please enter a description{Colors.ENDC}")
                continue

            add_cmd.execute(description)
            count += 1

        except Exception as e:
            print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_update_todo(update_cmd: UpdateCommand, list_cmd: ListCommand) -> None:
    """Handle updating a todo."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}✏️  Update Todo{Colors.ENDC}\n")

    # Show current todos first
    list_cmd.execute()

    try:
        id_str = input(f"\n{Colors.BLUE}Enter todo ID to update:{Colors.ENDC} ").strip()
        if not id_str:
            return

        new_desc = input(f"{Colors.BLUE}Enter new description:{Colors.ENDC} ").strip()
        if not new_desc:
            print(f"{Colors.YELLOW}⚠ Update cancelled (empty description){Colors.ENDC}")
            return

        update_cmd.execute(id_str, new_desc)

    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_complete_todo(complete_cmd: CompleteCommand, list_cmd: ListCommand) -> None:
    """Handle completing a todo."""
    print(f"\n{Colors.BOLD}{Colors.YELLOW}✓ Complete Todo{Colors.ENDC}\n")

    # Show current todos first
    list_cmd.execute()

    try:
        id_str = input(f"\n{Colors.YELLOW}Enter todo ID to mark complete:{Colors.ENDC} ").strip()
        if not id_str:
            return

        complete_cmd.execute(id_str)

    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_delete_todo(delete_cmd: DeleteCommand, list_cmd: ListCommand) -> None:
    """Handle deleting a todo."""
    print(f"\n{Colors.BOLD}{Colors.RED}🗑️  Delete Todo{Colors.ENDC}\n")

    # Show current todos first
    list_cmd.execute()

    try:
        id_str = input(f"\n{Colors.RED}Enter todo ID to delete:{Colors.ENDC} ").strip()
        if not id_str:
            return

        confirm = input(f"{Colors.YELLOW}Are you sure? (y/n):{Colors.ENDC} ").strip().lower()
        if confirm != 'y':
            print(f"{Colors.CYAN}✓ Delete cancelled{Colors.ENDC}")
            return

        delete_cmd.execute(id_str)

    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def main() -> None:
    """Main application entry point with interactive menu."""
    # Composition root - Dependency injection
    repository = InMemoryTodoRepository()
    renderer = Renderer()

    # Create use cases
    add_todo = AddTodo(repository)
    list_todos = ListTodos(repository)
    complete_todo = CompleteTodo(repository)
    update_todo = UpdateTodo(repository)
    delete_todo = DeleteTodo(repository)

    # Create CLI commands
    add_cmd = AddCommand(add_todo, renderer)
    list_cmd = ListCommand(list_todos, renderer)
    complete_cmd = CompleteCommand(complete_todo, renderer)
    update_cmd = UpdateCommand(update_todo, renderer)
    delete_cmd = DeleteCommand(delete_todo, renderer)
    help_cmd = HelpCommand(renderer)

    logger.info("TodoZen application started (interactive mode)")

    # Main menu loop
    while True:
        try:
            print_main_menu()
            choice = input(f"{Colors.BOLD}Your choice:{Colors.ENDC} ").strip().lower()

            if choice in ("0", "exit"):
                print(f"\n{Colors.CYAN}👋 Goodbye! Thanks for using TodoZen!{Colors.ENDC}\n")
                logger.info("TodoZen application exited normally")
                break

            elif choice in ("1", "let's go", "lets go", "start"):
                logger.info("User entered todo management mode")

                # Sub-menu loop (todo actions)
                while True:
                    try:
                        print_action_menu()
                        action = input(f"{Colors.BOLD}Action:{Colors.ENDC} ").strip().lower()

                        if action in ("0", "exit"):
                            print(f"\n{Colors.CYAN}👋 Goodbye! Thanks for using TodoZen!{Colors.ENDC}\n")
                            logger.info("TodoZen application exited from action menu")
                            return

                        elif action in ("c", "continue"):
                            print(f"{Colors.CYAN}↩ Returning to main menu...{Colors.ENDC}")
                            break

                        elif action in ("1", "a", "add"):
                            handle_add_todo(add_cmd)

                        elif action in ("2", "l", "list"):
                            print(f"\n{Colors.BOLD}{Colors.CYAN}📋 Current Todos{Colors.ENDC}\n")
                            list_cmd.execute()

                        elif action in ("3", "u", "update"):
                            handle_update_todo(update_cmd, list_cmd)

                        elif action in ("4", "complete"):
                            handle_complete_todo(complete_cmd, list_cmd)

                        elif action in ("5", "delete"):
                            handle_delete_todo(delete_cmd, list_cmd)

                        else:
                            print(f"{Colors.RED}✗ Unknown action: {action}{Colors.ENDC}")
                            print(f"{Colors.YELLOW}💡 Tip: Use numbers (1-5, 0) or letters (a/l/u){Colors.ENDC}")

                    except KeyboardInterrupt:
                        print(f"\n{Colors.CYAN}↩ Returning to main menu...{Colors.ENDC}")
                        break

            else:
                print(f"{Colors.RED}✗ Invalid choice. Please enter 1 to start or 0 to exit.{Colors.ENDC}")

        except KeyboardInterrupt:
            print(f"\n{Colors.CYAN}👋 Goodbye!{Colors.ENDC}\n")
            logger.info("TodoZen application interrupted by user (Ctrl+C)")
            break
        except Exception as e:
            print(f"{Colors.RED}✗ Unexpected error: {e}{Colors.ENDC}")
            logger.error(f"Unexpected error: {e}", exc_info=True)


if __name__ == "__main__":
    main()
