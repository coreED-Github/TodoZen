"""School Admission Management CLI - Interactive Form-Based Interface."""

import logging
import sys
from datetime import datetime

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
    print(f"{Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}  {Colors.BOLD}{Colors.BLUE}🎓 School Admission Management System{Colors.ENDC}     {Colors.BOLD}{Colors.CYAN}║{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}╚═══════════════════════════════════════════════╝{Colors.ENDC}\n")


def print_start_menu() -> None:
    """Print start screen menu."""
    print(f"{Colors.BOLD}Welcome! What would you like to do?{Colors.ENDC}\n")
    print(f"  {Colors.GREEN}{Colors.BOLD}1{Colors.ENDC} → {Colors.GREEN}Let's go!{Colors.ENDC} (Start managing admissions)")
    print(f"  {Colors.YELLOW}{Colors.BOLD}0{Colors.ENDC} → {Colors.YELLOW}Exit{Colors.ENDC}\n")


def print_main_menu() -> None:
    """Print main action menu."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}═══ Admission Management ═══{Colors.ENDC}\n")
    print(f"  {Colors.GREEN}1{Colors.ENDC} / {Colors.GREEN}a{Colors.ENDC} → Add Student")
    print(f"  {Colors.CYAN}2{Colors.ENDC} / {Colors.CYAN}l{Colors.ENDC} → List Students")
    print(f"  {Colors.BLUE}3{Colors.ENDC} / {Colors.BLUE}u{Colors.ENDC} → Update Student")
    print(f"  {Colors.YELLOW}4{Colors.ENDC} / {Colors.YELLOW}c{Colors.ENDC} → Complete Admission")
    print(f"  {Colors.RED}5{Colors.ENDC} / {Colors.RED}d{Colors.ENDC} → Delete Student")
    print(f"  {Colors.YELLOW}0{Colors.ENDC} → Exit\n")


def print_students_table(students: list) -> None:
    """Print students in professional table format."""
    if not students:
        print(f"{Colors.YELLOW}📋 No students registered yet.{Colors.ENDC}\n")
        return

    print(f"\n{Colors.BOLD}{Colors.CYAN}📋 Registered Students{Colors.ENDC}\n")
    print(f"{Colors.BOLD}{'Serial':<8} {'Name':<25} {'Class':<10} {'ID':<10} {'Status':<15}{Colors.ENDC}")
    print(f"{Colors.CYAN}{'─'*70}{Colors.ENDC}")

    for idx, student in enumerate(students, 1):
        # Parse student data from description (format: "Name: X | Class: Y")
        parts = student.description.split(" | ")
        name = parts[0].replace("Name: ", "") if len(parts) > 0 else "Unknown"
        class_grade = parts[1].replace("Class: ", "") if len(parts) > 1 else "N/A"

        # Status with color
        if student.status.value == "completed":
            status = f"{Colors.GREEN}✓ Admitted{Colors.ENDC}"
        else:
            status = f"{Colors.YELLOW}○ Pending{Colors.ENDC}"

        print(f"{idx:<8} {name:<25} {class_grade:<10} {student.id:<10} {status}")

    print(f"{Colors.CYAN}{'─'*70}{Colors.ENDC}\n")


def handle_add_student(add_use_case: AddTodo) -> None:
    """Handle adding students via interactive form."""
    print(f"\n{Colors.BOLD}{Colors.GREEN}➕ Add New Student(s){Colors.ENDC}\n")

    while True:
        try:
            # Get student name
            name = input(f"{Colors.BOLD}Enter student full name:{Colors.ENDC} ").strip()
            if not name:
                print(f"{Colors.YELLOW}⚠ Name cannot be empty{Colors.ENDC}")
                continue

            # Get class/grade
            class_grade = input(f"{Colors.BOLD}Enter class/grade:{Colors.ENDC} ").strip()
            if not class_grade:
                print(f"{Colors.YELLOW}⚠ Class cannot be empty{Colors.ENDC}")
                continue

            # Create student entry (using Todo description field to store structured data)
            description = f"Name: {name} | Class: {class_grade}"
            student = add_use_case.execute(description)

            print(f"{Colors.GREEN}✓ Student added successfully!{Colors.ENDC}")
            print(f"{Colors.CYAN}  → ID: {student.id} | Name: {name} | Class: {class_grade}{Colors.ENDC}\n")

            # Ask to add another
            another = input(f"{Colors.BOLD}Add another student? (y/n):{Colors.ENDC} ").strip().lower()
            if another != 'y':
                print(f"{Colors.CYAN}↩ Returning to main menu...{Colors.ENDC}")
                break

        except Exception as e:
            print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")
            break


def handle_list_students(list_use_case: ListTodos) -> None:
    """Handle listing students."""
    students = list_use_case.execute()
    print_students_table(students)


def handle_update_student(update_use_case: UpdateTodo, list_use_case: ListTodos) -> None:
    """Handle updating student details."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}✏️  Update Student Details{Colors.ENDC}\n")

    students = list_use_case.execute()
    if not students:
        print(f"{Colors.YELLOW}📋 No students to update.{Colors.ENDC}\n")
        return

    print_students_table(students)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to update:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(students):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        student = students[serial - 1]

        # Get new details
        name = input(f"{Colors.BOLD}Enter new name (or press Enter to keep):{Colors.ENDC} ").strip()
        class_grade = input(f"{Colors.BOLD}Enter new class (or press Enter to keep):{Colors.ENDC} ").strip()

        # Parse current details
        parts = student.description.split(" | ")
        current_name = parts[0].replace("Name: ", "") if len(parts) > 0 else ""
        current_class = parts[1].replace("Class: ", "") if len(parts) > 1 else ""

        # Use new or keep current
        new_name = name if name else current_name
        new_class = class_grade if class_grade else current_class

        new_description = f"Name: {new_name} | Class: {new_class}"
        update_use_case.execute(student.id, new_description)

        print(f"{Colors.GREEN}✓ Student updated successfully!{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError, ValidationError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_complete_admission(complete_use_case: CompleteTodo, list_use_case: ListTodos) -> None:
    """Handle marking admission as completed."""
    print(f"\n{Colors.BOLD}{Colors.GREEN}✓ Complete Admission{Colors.ENDC}\n")

    students = list_use_case.execute()
    if not students:
        print(f"{Colors.YELLOW}📋 No students to process.{Colors.ENDC}\n")
        return

    print_students_table(students)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to mark as admitted:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(students):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        student = students[serial - 1]
        complete_use_case.execute(student.id)

        print(f"{Colors.GREEN}✓ Admission completed! Student marked as ADMITTED.{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def handle_delete_student(delete_use_case: DeleteTodo, list_use_case: ListTodos) -> None:
    """Handle deleting student record."""
    print(f"\n{Colors.BOLD}{Colors.RED}🗑️  Delete Student Record{Colors.ENDC}\n")

    students = list_use_case.execute()
    if not students:
        print(f"{Colors.YELLOW}📋 No students to delete.{Colors.ENDC}\n")
        return

    print_students_table(students)

    try:
        serial_str = input(f"{Colors.BOLD}Enter serial number to delete:{Colors.ENDC} ").strip()
        if not serial_str:
            return

        serial = int(serial_str)
        if serial < 1 or serial > len(students):
            print(f"{Colors.RED}✗ Invalid serial number{Colors.ENDC}")
            return

        student = students[serial - 1]

        # Confirmation
        confirm = input(f"{Colors.YELLOW}⚠ Are you sure you want to delete this record? (y/n):{Colors.ENDC} ").strip().lower()
        if confirm != 'y':
            print(f"{Colors.CYAN}✓ Deletion cancelled{Colors.ENDC}")
            return

        delete_use_case.execute(student.id)
        print(f"{Colors.GREEN}✓ Student record deleted successfully!{Colors.ENDC}\n")

    except (ValueError, TodoNotFoundError) as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.ENDC}")


def main() -> None:
    """Main application entry point with state-based menu system."""
    # Composition root - Dependency injection
    repository = InMemoryTodoRepository()
    renderer = Renderer()

    # Create use cases (reusing existing Clean Architecture)
    add_student = AddTodo(repository)
    list_students = ListTodos(repository)
    complete_admission = CompleteTodo(repository)
    update_student = UpdateTodo(repository)
    delete_student = DeleteTodo(repository)

    logger.info("School Admission Management System started")

    # Start screen loop
    while True:
        try:
            print_header()
            print_start_menu()

            choice = input(f"{Colors.BOLD}Your choice:{Colors.ENDC} ").strip()

            # Exit from start screen
            if choice in ("0", "exit"):
                print(f"\n{Colors.CYAN}👋 Thank you for using School Admission System!{Colors.ENDC}\n")
                logger.info("Application exited from start screen")
                break

            # Enter main menu
            elif choice == "1":
                logger.info("User entered admission management mode")

                # Main menu loop (state-based navigation)
                while True:
                    try:
                        print_main_menu()
                        action = input(f"{Colors.BOLD}Select action:{Colors.ENDC} ").strip().lower()

                        # Exit from main menu
                        if action in ("0", "exit"):
                            print(f"\n{Colors.CYAN}👋 Thank you for using School Admission System!{Colors.ENDC}\n")
                            logger.info("Application exited from main menu")
                            return

                        # Add Student (1 or a)
                        elif action in ("1", "a"):
                            handle_add_student(add_student)

                        # List Students (2 or l)
                        elif action in ("2", "l"):
                            handle_list_students(list_students)

                        # Update Student (3 or u)
                        elif action in ("3", "u"):
                            handle_update_student(update_student, list_students)

                        # Complete Admission (4 or c)
                        elif action in ("4", "c"):
                            handle_complete_admission(complete_admission, list_students)

                        # Delete Student (5 or d)
                        elif action in ("5", "d"):
                            handle_delete_student(delete_student, list_students)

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
