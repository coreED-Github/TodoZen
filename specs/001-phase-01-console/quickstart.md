# Quickstart Guide: Phase I - In-Memory Python Console Todo App

**Feature**: Phase I Console Todo App
**Date**: 2026-01-01
**Status**: Ready for Implementation

## Overview

This guide covers setup, running, and testing the Phase I todo application. Phase I is a console-based REPL with in-memory storage—perfect for learning Clean Architecture principles before adding persistence (Phase II) and AI (Phase III).

---

## Prerequisites

### Required

- **Python 3.13+**
  - Check version: `python --version` or `python3 --version`
  - Download: [python.org](https://python.org)

- **UV** (Astral's fast Python package manager)
  - Install: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Or via pip: `pip install uv`
  - Verify: `uv --version`

### Optional (for development)

- **Git** (for version control and branch management)
- **mypy** (type checking—installed via UV)
- **Black** (code formatting—installed via UV)

---

## Setup Instructions

### 1. Clone Repository and Checkout Branch

```bash
# Clone the repository
git clone <repository-url>
cd TodoZen

# Checkout Phase I branch
git checkout 001-phase-01-console

# Verify you're on the correct branch
git branch
# Should show: * 001-phase-01-console
```

### 2. Install Dependencies

```bash
# Install all dependencies (dev + runtime) via UV
uv sync

# This creates a virtual environment and installs:
# - pydantic (domain model validation)
# - pytest + pytest-cov (testing)
# - mypy (type checking)
# - black + isort (code formatting)
```

**Expected Output**:
```
Resolved 12 packages in 150ms
Installed 12 packages in 85ms
 + pydantic==2.x.x
 + pytest==8.x.x
 + ...
```

### 3. Verify Setup

```bash
# Check Python version
uv run python --version
# Expected: Python 3.13.x

# Run basic import test
uv run python -c "import pydantic; print('✓ Setup successful')"
# Expected: ✓ Setup successful
```

---

## Running the Application

### Start the REPL

```bash
uv run python -m src.main
```

**Expected Output**:
```
📋 TodoZen - Phase I
Type 'help' for commands, 'exit' to quit.

todozen>
```

### Example Session

```
todozen> help
Available commands:
  add <description>     - Add a new todo
  list                  - List all todos
  update <id> <desc>    - Update todo description
  complete <id>         - Mark todo as complete
  delete <id>           - Delete a todo
  help                  - Show this help
  exit                  - Exit application

todozen> add Buy groceries
✓ Added todo #1: Buy groceries

todozen> add Write documentation
✓ Added todo #2: Write documentation

todozen> list
📋 Your Todos:
  ○ #1: Buy groceries [pending]
  ○ #2: Write documentation [pending]

todozen> complete 1
✓ Marked todo #1 as completed

todozen> list
📋 Your Todos:
  ✓ #1: Buy groceries [completed]
  ○ #2: Write documentation [pending]

todozen> update 2 Write comprehensive documentation
✓ Updated todo #2

todozen> list
📋 Your Todos:
  ✓ #1: Buy groceries [completed]
  ○ #2: Write comprehensive documentation [pending]

todozen> delete 1
✓ Deleted todo #1

todozen> list
📋 Your Todos:
  ○ #2: Write comprehensive documentation [pending]

todozen> exit
👋 Goodbye!
```

---

## Running Tests

### Run All Tests

```bash
# Run all tests with coverage report
uv run pytest --cov=src --cov-report=term-missing

# Expected output:
# ===== test session starts =====
# collected 42 items
#
# tests/unit/domain/test_entities.py ........ [ 19%]
# tests/unit/application/test_add_todo.py ... [ 26%]
# ...
# ----------- coverage: 85% -----------
```

### Run Specific Test Suite

```bash
# Unit tests only
uv run pytest tests/unit/

# Integration tests only
uv run pytest tests/integration/

# Specific test file
uv run pytest tests/unit/domain/test_entities.py

# Specific test function
uv run pytest tests/unit/domain/test_entities.py::test_todo_creation
```

### Run Tests with Verbose Output

```bash
uv run pytest -v
```

### Run Tests in Watch Mode (with pytest-watch)

```bash
# Install pytest-watch (optional)
uv add --dev pytest-watch

# Run tests on file changes
uv run ptw
```

---

## Code Quality Checks

### Type Checking with mypy

```bash
# Check all source code
uv run mypy src/

# Expected output (no errors):
# Success: no issues found in 15 source files
```

### Code Formatting

```bash
# Check formatting (dry-run)
uv run black --check src/ tests/

# Apply formatting
uv run black src/ tests/

# Sort imports
uv run isort src/ tests/
```

### Run All Quality Checks

```bash
# Combined script (add to Makefile or shell script)
uv run black --check src/ tests/ && \
uv run isort --check src/ tests/ && \
uv run mypy src/ && \
uv run pytest --cov=src --cov-report=term-missing
```

---

## Project Structure

```
TodoZen/
├── src/
│   ├── domain/              # Business entities and rules
│   │   ├── entities.py      # Todo entity
│   │   ├── value_objects.py # TodoStatus enum
│   │   └── exceptions.py    # Domain exceptions
│   ├── application/         # Use cases (business logic orchestration)
│   │   ├── interfaces.py    # TodoRepository protocol
│   │   └── use_cases/       # AddTodo, ListTodos, etc.
│   ├── infrastructure/      # External concerns (storage, etc.)
│   │   └── repositories/    # InMemoryTodoRepository
│   ├── cli/                 # Command-line interface
│   │   ├── commands.py      # Command implementations
│   │   ├── parser.py        # Command parser
│   │   ├── renderer.py      # Output formatting
│   │   └── validators.py    # Input validation
│   └── main.py              # Composition root (dependency injection)
│
├── tests/
│   ├── unit/                # Isolated unit tests (with mocks)
│   │   ├── domain/          # Domain model tests
│   │   ├── application/     # Use case tests
│   │   └── infrastructure/  # Repository tests
│   ├── integration/         # End-to-end tests (real components)
│   │   ├── test_cli_commands.py     # User story scenarios
│   │   └── test_app_lifecycle.py    # App initialization tests
│   └── conftest.py          # Pytest fixtures
│
├── specs/001-phase-01-console/
│   ├── spec.md              # Feature specification
│   ├── plan.md              # Implementation plan
│   ├── research.md          # Architecture decisions
│   ├── data-model.md        # This file
│   └── quickstart.md        # This file
│
├── pyproject.toml           # UV project configuration
├── uv.lock                  # Dependency lock file
├── README.md                # Project overview
└── .gitignore               # Python-specific ignores
```

---

## Troubleshooting

### Issue: `python` command not found

**Solution**: Try `python3` instead, or add Python to PATH.

```bash
# On macOS/Linux
which python3

# On Windows
where python
```

### Issue: `uv` command not found

**Solution**: Install UV or use pip fallback:

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or use pip with venv
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt  # (if requirements.txt exists)
```

### Issue: Import errors (`ModuleNotFoundError`)

**Solution**: Ensure you're running from repository root:

```bash
# Check current directory
pwd
# Should be: /path/to/TodoZen

# Run with python -m to use package-relative imports
uv run python -m src.main
```

### Issue: Tests fail due to missing fixtures

**Solution**: Ensure `conftest.py` is in `tests/` directory and UV installed dev dependencies:

```bash
uv sync --dev
```

### Issue: Type errors from mypy

**Solution**: Check that all functions have type hints and imports are correct:

```bash
# Run mypy with detailed output
uv run mypy src/ --show-error-codes
```

---

## Development Workflow

### 1. Create a New Feature (Example: Add "Priority" Field)

```bash
# 1. Write failing tests first (TDD Red phase)
# Edit: tests/unit/domain/test_entities.py
# Add test for priority field

# 2. Run tests (should fail)
uv run pytest tests/unit/domain/test_entities.py

# 3. Implement feature (TDD Green phase)
# Edit: src/domain/entities.py
# Add priority field to Todo entity

# 4. Run tests (should pass)
uv run pytest tests/unit/domain/test_entities.py

# 5. Refactor if needed (TDD Refactor phase)

# 6. Run all tests and quality checks
uv run pytest --cov=src
uv run mypy src/
uv run black src/ tests/
```

### 2. Git Workflow

```bash
# Commit after each completed task
git add src/ tests/
git commit -m "feat: add priority field to Todo entity

- Add priority enum (LOW, MEDIUM, HIGH)
- Update Todo entity with priority field
- Add unit tests for priority validation

🤖 Generated with Claude Code
Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"

# Push to remote
git push origin 001-phase-01-console
```

---

## Performance Expectations

| Operation     | Expected Time | Max Todos Tested |
|---------------|---------------|------------------|
| Add todo      | <10ms         | 1,000            |
| List todos    | <100ms        | 1,000            |
| Complete todo | <10ms         | 1,000            |
| Update todo   | <10ms         | 1,000            |
| Delete todo   | <10ms         | 1,000            |
| App startup   | <50ms         | N/A              |

Phase I is designed to handle up to 1,000 todos per session without noticeable performance degradation.

---

## Next Steps

1. ✅ **Setup Complete**: Application runs and tests pass
2. **Explore Code**: Read through `src/domain/entities.py` to understand domain model
3. **Run Tests**: Familiarize yourself with test structure (`tests/unit/`, `tests/integration/`)
4. **Add Features**: Follow TDD workflow to extend functionality
5. **Phase II**: After Phase I completion, migrate to FastAPI + database (see constitution)

---

## Getting Help

- **Constitution**: See `.specify/memory/constitution.md` for project principles
- **Architecture Decisions**: See `specs/001-phase-01-console/research.md`
- **Data Model**: See `specs/001-phase-01-console/data-model.md`
- **Implementation Plan**: See `specs/001-phase-01-console/plan.md`

---

**Status**: ✅ Ready for Development
**Next Command**: `/sp.tasks` to generate detailed task breakdown
