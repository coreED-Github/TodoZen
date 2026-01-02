"""TodoZen Phase I - Interactive Menu-Driven CLI."""

import logging
import sys

from src.application.use_cases.add_todo import AddTodo
from src.application.use_cases.complete_todo import CompleteTodo
from src.application.use_cases.delete_todo import DeleteTodo
from src.application.use_cases.list_todos import ListTodos
from src.application.use_cases.update_todo import UpdateTodo
from src.cli.renderer import Renderer
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository
from src.domain.exceptions import TodoNotFoundError
from pydantic import ValidationError

# ANSI color codes for professional terminal output
class Colors:
    """ANSI color codes for terminal styling."""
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
    format="%(asctime)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


def print_header() -> None:
    """Print application header."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}╔═══════════════════════════════════════════════╗{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}  {Colors.BOLD}{Colors.BLUE}📋 TodoZen - Phase I{Colors.ENDC}                     {Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}╚═══════════════════════════════════════════════╝{Colors.ENDC}\n")


def print_start_menu() -> None:
    """Print start screen menu."""
    print(f"{Colors.BOLD}Welcome! What would you like to do?{Colors.ENDC}\n")
    print(f"  {Colors.GREEN}{Colors.BOLD}1{Colors.ENDC} → {Colors.GREEN}Let's go!{Colors.ENDC} (Start managing todos)")
    print(f"  {Colors.YELLOW}{Colors.BOLD}0{Colors.ENDC} → {Colors.YELLOW}Exit{Colors.ENDC}\n")


def print_main_menu() -> None:
    """Print main action menu."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}═══ Todo Management ═══{Colors.ENDC}\n")
    print(f"  {Colors.GREEN}1{Colors.ENDC} / {Colors.GREEN}a{Colors.ENDC} → Add Todo")
    print(f"  {Colors.CYAN}2{Colors.ENDC} / {Colors.CYAN}l{Colors.ENDC} → List Todos")
    print(f"  {Colors.BLUE}3{Colors.ENDC} / {Colors.BLUE}u{Colors.ENDC} → Update Todo")
    print(f"  {Colors.YELLOW}4{Colors.ENDC} / {Colors.YELLOW}c{Colors.ENDC} → Complete Todo")
    print(f"  {Colors.RED}5{Colors.ENDC} / {Colors.RED}d{Colors.ENDC} → Delete Todo")
    print(f"  {Colors.YELLOW}0{Colors.ENDC} → Exit\n")


def print_todos_table(todos: list) -> None:
    """Print todos in professional table format."""
    if not todos:
        print(f"{Colors.YELLOW}📋 No todos yet.{Colors.ENDC}\n")
        return

    print(f"\n{Colors.BOLD}{Colors.CYAN}📋 Your Todos{Colors.ENDC}\n")
    print(f"{Colors.BOLD}{'Serial':<8} {'Description':<40} {'ID':<10} {'Status':<15}{Colors.ENDC}")
    print(f"{Colors.CYAN}{'─'*75}{Colors.ENDC}")

    for idx, todo in enumerate(todos, 1):
        # Status with color
        if todo.status.value == "completed":
            status = f"{Colors.GREEN}✓ Completed{Colors.ENDC}"
        else:
            status = f"{Colors.YELLOW}○ Pending{Colors.ENDC}"

        # Truncate description if too long
        description = todo.description if len(todo.description) <= 40 else todo.description[:37] + "..."

        print(f"{idx:<8} {description:<40} {todo.id:<10} {status}")

    print(f"{Colors.CYAN}{'─'*75}{Colors.ENDC}\n")


def handle_add_todo(add_use_case: AddTodo) -> None:
    """Handle adding todos via interactive form."""
    print(f"\n{Colors.BOLD}{Colors.GREEN}➕ Add New Todo(s){Colors.ENDC}\n")

    while True:
        try:
            # Get todo description
            description = input(f"{Colors.BOLD}Enter todo description:{Colors.ENDC} ").strip()
            if not description:
                print(f"{Colors.YELLOW}⚠ Description cannot be empty{Colors.ENDC}")
                continue

            # Create todo entry
            todo = add_use_case.execute(description)

            print(f"{Colors.GREEN}✓ Todo added successfully!{Colors.ENDC}")
            print(f"{Colors.CYAN}  → ID: {todo.id} | Description: {todo.description}{Colors.ENDC}\n")

            # Ask to add another
            another = input(f"{Colors.BOLD}Add another todo? (y/n):{Colors.ENDC} ").strip().lower()
            if another != 'y':
                print(f"{Colors.CYAN}↩ Returning to main menu...{Colors.ENDC}")
                break

        except Exception as e:
            print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")
            break


def handle_list_todos(list_use_case: ListTodos) -> None:
    """Handle listing todos."""
    todos = list_use_case.execute()
    print_todos_table(todos)


def handle_update_todo(update_use_case: UpdateTodo, list_use_case: ListTodos) -> None:
    """Handle updating todo details."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}✏️  Update Todo{Colors.ENDC}\n")

    todos = list_use_case.execute()
    if not todos:
        print(f"{Colors.YELLOW}📋 No todos to update.{Colors.ENDC}\n")
        return

    print_todos_table(todos)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to update:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(todos):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        todo = todos[serial - 1]

        # Get new description
        new_description = input(f"{Colors.BOLD}Enter new description:{Colors.ENDC} ").strip()
        if not new_description:
            print(f"{Colors.YELLOW}⚠ Description cannot be empty{Colors.ENDC}")
            return

        update_use_case.execute(todo.id, new_description)
        print(f"{Colors.GREEN}✓ Todo updated successfully!{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError, ValidationError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_complete_todo(complete_use_case: CompleteTodo, list_use_case: ListTodos) -> None:
    """Handle marking todo as completed."""
    print(f"\n{Colors.BOLD}{Colors.GREEN}✓ Complete Todo{Colors.ENDC}\n")

    todos = list_use_case.execute()
    if not todos:
        print(f"{Colors.YELLOW}📋 No todos to complete.{Colors.ENDC}\n")
        return

    print_todos_table(todos)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to mark as complete:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(todos):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        todo = todos[serial - 1]
        complete_use_case.execute(todo.id)

        print(f"{Colors.GREEN}✓ Todo marked as completed!{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_delete_todo(delete_use_case: DeleteTodo, list_use_case: ListTodos) -> None:
    """Handle deleting todo."""
    print(f"\n{Colors.BOLD}{Colors.RED}🗑️  Delete Todo{Colors.ENDC}\n")

    todos = list_use_case.execute()
    if not todos:
        print(f"{Colors.YELLOW}📋 No todos to delete.{Colors.ENDC}\n")
        return

    print_todos_table(todos)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to delete:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(todos):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        todo = todos[serial - 1]

        # Confirmation
        confirm = input(f"{Colors.YELLOW}⚠ Are you sure you want to delete this todo? (y/n):{Colors.ENDC} ").strip().lower()
        if confirm != 'y':
            print(f"{Colors.CYAN}✓ Deletion cancelled{Colors.ENDC}")
            return

        delete_use_case.execute(todo.id)
        print(f"{Colors.GREEN}✓ Todo deleted successfully!{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def main() -> None:
    """Main application entry point with state-based menu system."""
    # Composition root - Dependency injection
    repository = InMemoryTodoRepository()
    renderer = Renderer()

    # Create use cases (reusing existing Clean Architecture)
    add_todo = AddTodo(repository)
    list_todos = ListTodos(repository)
    complete_todo = CompleteTodo(repository)
    update_todo = UpdateTodo(repository)
    delete_todo = DeleteTodo(repository)

    logger.info("TodoZen application started")

    # Start screen loop
    while True:
        try:
            print_header()
            print_start_menu()

            choice = input(f"{Colors.BOLD}Your choice:{Colors.ENDC} ").strip()

            # Exit from start screen
            if choice in ("0", "exit"):
                print(f"\n{Colors.CYAN}👋 Thank you for using TodoZen!{Colors.ENDC}\n")
                logger.info("Application exited from start screen")
                break

            # Enter main menu
            elif choice == "1":
                logger.info("User entered todo management mode")

                # Main menu loop (state-based navigation)
                while True:
                    try:
                        print_main_menu()
                        action = input(f"{Colors.BOLD}Select action:{Colors.ENDC} ").strip().lower()

                        # Exit from main menu
                        if action in ("0", "exit"):
                            print(f"\n{Colors.CYAN}👋 Thank you for using TodoZen!{Colors.ENDC}\n")
                            logger.info("Application exited from main menu")
                            return

                        # Add Todo (1 or a)
                        elif action in ("1", "a"):
                            handle_add_todo(add_todo)

                        # List Todos (2 or l)
                        elif action in ("2", "l"):
                            handle_list_todos(list_todos)

                        # Update Todo (3 or u)
                        elif action in ("3", "u"):
                            handle_update_todo(update_todo, list_todos)

                        # Complete Todo (4 or c)
                        elif action in ("4", "c"):
                            handle_complete_todo(complete_todo, list_todos)

                        # Delete Todo (5 or d)
                        elif action in ("5", "d"):
                            handle_delete_todo(delete_todo, list_todos)

                        else:
                            print(f"{Colors.RED}✗ Invalid choice. Please select 1-5 or 0.{Colors.ENDC}")

                    except KeyboardInterrupt:
                        print(f"\n{Colors.CYAN}↩ Returning to start screen...{Colors.ENDC}")
                        break
                    except Exception as e:
                        print(f"{Colors.RED}✗ Unexpected error: {e}{Colors.ENDC}")
                        logger.error(f"Unexpected error: {e}", exc_info=True)

            else:
                print(f"{Colors.RED}✗ Invalid choice. Please enter 1 to start or 0 to exit.{Colors.ENDC}\n")

        except KeyboardInterrupt:
            print(f"\n{Colors.CYAN}👋 Goodbye!{Colors.ENDC}\n")
            logger.info("Application interrupted by user (Ctrl+C)")
            break
        except Exception as e:
            print(f"{Colors.RED}✗ Unexpected error: {e}{Colors.ENDC}")
            logger.error(f"Unexpected error: {e}", exc_info=True)


if __name__ == "__main__":
    main()
