# Implementation Plan: Phase I - In-Memory Python Console Todo App

**Branch**: `001-phase-01-console` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase-01-console/spec.md`

## Summary

Implement a CLI-based todo application using Clean Architecture principles with in-memory storage. The system will support full CRUD operations (add, list, update, delete, complete) via command-line interface, following TDD practices and ensuring the architecture is extensible for future phases (web, AI, cloud).

**Core Approach**: Clean Architecture with dependency flow CLI → Application → Domain, enabling business logic reuse across all future phases.

## Technical Context

**Language/Version**: Python 3.13+ (per user requirement; constitution minimum is 3.11+)
**Primary Dependencies**:
- Pydantic 2.x (domain model validation and serialization)
- pytest 8.x (testing framework)
- pytest-cov (test coverage reporting)
**Storage**: In-memory Python dict (repository pattern for future DB migration)
**Testing**: pytest with unit tests (domain/application) + integration tests (CLI commands)
**Target Platform**: Cross-platform CLI (Windows, macOS, Linux)
**Project Type**: Single Python application (console-based)
**Performance Goals**:
- Add/update/delete operations complete in <100ms for lists up to 1,000 todos
- List command completes in <1 second for 1,000 todos
- Zero startup latency (pure Python, no heavy frameworks)
**Constraints**:
- No persistence (in-memory only)
- No external storage (no files, no database)
- No web framework
- Clean Architecture with strict layer separation
- Repository abstraction for Phase II database migration
**Scale/Scope**: Single-user, single-session, up to 1,000 todos per session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Standards (from Constitution)

**✅ Language**: Python 3.13+ (exceeds minimum 3.11+)
**✅ Storage**: In-memory dict/list (no external storage)
**✅ Interface**: Console-only CLI (no web framework)
**✅ Dependencies**: Minimal (Pydantic for validation, pytest for testing)
**✅ Business Logic Separation**: Clean Architecture ensures domain/application/interface separation

### Core Principles Compliance

**✅ I. Correctness First**:
- TDD mandatory: tests written before implementation
- Acceptance tests for all 5 user stories
- 80%+ test coverage for critical paths

**✅ II. Incremental Evolution**:
- Repository abstraction enables Phase II database migration without changing use cases
- Domain models designed for serialization (Pydantic → JSON → API in Phase II)
- CLI layer completely replaceable with web UI in Phase II

**✅ III. Simplicity & Clarity**:
- Standard Python idioms (dataclasses, type hints, simple functions)
- No esoteric patterns—Clean Architecture is well-documented and widely understood
- Clear module naming: `domain`, `application`, `cli`, `main`

**✅ IV. In-Memory First, Persistent Later**:
- Pure in-memory storage (dict-based repository)
- Repository interface abstraction allows swapping to SQLModel in Phase II
- No premature file I/O or database code

**✅ V. AI-Native Readiness**:
- Use cases exposed as discrete functions (AddTodo, ListTodos, etc.)
- Clear input/output contracts (suitable for agent tool definitions in Phase III)
- Deterministic behavior (no random IDs, consistent ordering)
- Structured error responses (machine-readable for agents)

**✅ VI. Production-Grade Mindset**:
- Proper project structure (`src/`, `tests/`)
- Dependencies managed via `uv` (pyproject.toml)
- Type hints mandatory (mypy validation)
- Error handling (no bare exceptions)
- Logging with consistent levels
- Black formatter + isort for code style

**✅ VII. Test-First Development**:
- Red-Green-Refactor cycle enforced
- Unit tests for domain models and use cases
- Integration tests for CLI commands
- Minimum 80% coverage for critical paths (use cases and domain logic)

### Constitution Gate Result: ✅ PASS

No violations detected. Architecture aligns with all Phase I standards and core principles.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-01-console/
├── spec.md                  # Feature specification
├── plan.md                  # This file (/sp.plan command output)
├── research.md              # Phase 0 output (architecture decisions)
├── data-model.md            # Phase 1 output (domain entities)
├── quickstart.md            # Phase 1 output (setup and run instructions)
└── checklists/
    └── requirements.md      # Specification quality checklist
```

### Source Code (repository root)

```text
# Clean Architecture structure for Phase I

src/
├── domain/
│   ├── __init__.py
│   ├── entities.py          # Todo entity (domain model)
│   ├── value_objects.py     # TodoStatus enum, TodoId value object
│   └── exceptions.py        # Domain exceptions (TodoNotFound, InvalidTodo)
│
├── application/
│   ├── __init__.py
│   ├── interfaces.py        # TodoRepository protocol (abstract interface)
│   └── use_cases/
│       ├── __init__.py
│       ├── add_todo.py      # AddTodo use case
│       ├── list_todos.py    # ListTodos use case
│       ├── update_todo.py   # UpdateTodo use case
│       ├── delete_todo.py   # DeleteTodo use case
│       └── complete_todo.py # CompleteTodo use case
│
├── infrastructure/
│   ├── __init__.py
│   └── repositories/
│       ├── __init__.py
│       └── in_memory_todo_repository.py  # In-memory dict implementation
│
├── cli/
│   ├── __init__.py
│   ├── commands.py          # Command definitions (add, list, update, delete, complete, exit, help)
│   ├── parser.py            # Argument parser (command routing)
│   ├── renderer.py          # Output formatting (pretty-print todos, errors)
│   └── validators.py        # Input validation (non-empty strings, valid IDs)
│
└── main.py                  # Composition root (dependency wiring, app loop)

tests/
├── unit/
│   ├── domain/
│   │   ├── test_entities.py           # Todo entity tests
│   │   └── test_value_objects.py      # TodoStatus, TodoId tests
│   ├── application/
│   │   ├── test_add_todo.py           # AddTodo use case tests
│   │   ├── test_list_todos.py         # ListTodos use case tests
│   │   ├── test_update_todo.py        # UpdateTodo use case tests
│   │   ├── test_delete_todo.py        # DeleteTodo use case tests
│   │   └── test_complete_todo.py      # CompleteTodo use case tests
│   └── infrastructure/
│       └── test_in_memory_repository.py  # Repository implementation tests
│
├── integration/
│   ├── test_cli_commands.py  # End-to-end CLI command tests (user story scenarios)
│   └── test_app_lifecycle.py  # App startup/shutdown, error handling
│
└── conftest.py               # Pytest fixtures (repository, use cases, test data)

# Configuration files (repository root)
pyproject.toml               # UV project configuration, dependencies
uv.lock                      # Dependency lock file
README.md                    # Project overview and setup instructions
.gitignore                   # Python-specific ignores
```

**Structure Decision**: Single Python application structure selected because Phase I is console-only with no multi-service complexity. The Clean Architecture layer separation (domain, application, infrastructure, cli) enables future phase transitions:
- Phase II: Replace `cli/` with `api/` (FastAPI) and add `frontend/`
- Phase III: Add `agents/` layer consuming use cases
- Phase IV-V: Containerize each layer as microservices

## Complexity Tracking

> **Phase I has no constitution violations requiring justification.**

This section remains empty. Clean Architecture is explicitly designed for evolvability and aligns perfectly with TodoZen's multi-phase roadmap.

## Architecture Design

### Clean Architecture Layers

#### 1. Domain Layer (`src/domain/`)

**Purpose**: Core business entities and rules, independent of all other layers.

**Components**:
- **`entities.py`**: `Todo` entity with id, description, status, created_at
- **`value_objects.py`**: `TodoStatus` enum (PENDING, COMPLETED), `TodoId` type alias (int)
- **`exceptions.py`**: `TodoNotFound`, `InvalidTodoDescription` exceptions

**Rules**:
- No dependencies on application, infrastructure, or cli layers
- Immutable where possible (Pydantic models with `frozen=True` where appropriate)
- Contains business validation (e.g., description cannot be empty)
- State transitions (pending → completed, idempotent)

**Example**:
```python
# domain/entities.py
from datetime import datetime
from pydantic import BaseModel, Field, field_validator
from .value_objects import TodoStatus, TodoId

class Todo(BaseModel):
    id: TodoId
    description: str = Field(min_length=1)
    status: TodoStatus = TodoStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.now)

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Description cannot be empty or whitespace")
        return v.strip()

    def mark_completed(self) -> 'Todo':
        """Return new Todo with completed status (immutable pattern)"""
        return self.model_copy(update={"status": TodoStatus.COMPLETED})
```

#### 2. Application Layer (`src/application/`)

**Purpose**: Use cases orchestrating business logic, depends only on domain layer.

**Components**:
- **`interfaces.py`**: `TodoRepository` protocol defining storage contract
- **`use_cases/`**: One use case per user action (AddTodo, ListTodos, UpdateTodo, DeleteTodo, CompleteTodo)

**Rules**:
- Depends on domain layer only (no infrastructure or cli dependencies)
- Each use case is a single-purpose function or class
- Use cases call repository via abstract interface
- Return domain entities or raise domain exceptions
- No I/O logic (delegated to infrastructure)

**Example**:
```python
# application/interfaces.py
from typing import Protocol
from src.domain.entities import Todo
from src.domain.value_objects import TodoId

class TodoRepository(Protocol):
    def add(self, todo: Todo) -> Todo: ...
    def get_by_id(self, todo_id: TodoId) -> Todo | None: ...
    def list_all(self) -> list[Todo]: ...
    def update(self, todo: Todo) -> Todo: ...
    def delete(self, todo_id: TodoId) -> bool: ...

# application/use_cases/add_todo.py
from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus
from src.application.interfaces import TodoRepository

class AddTodo:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def execute(self, description: str) -> Todo:
        """Add new todo with generated ID"""
        # Generate next ID (repository responsibility for now, DB auto-increment in Phase II)
        all_todos = self.repository.list_all()
        next_id = max((t.id for t in all_todos), default=0) + 1

        # Create domain entity (validation happens here)
        new_todo = Todo(id=next_id, description=description, status=TodoStatus.PENDING)

        # Persist via repository
        return self.repository.add(new_todo)
```

#### 3. Infrastructure Layer (`src/infrastructure/`)

**Purpose**: Concrete implementations of application interfaces (storage, external services).

**Components**:
- **`repositories/in_memory_todo_repository.py`**: In-memory dict-based implementation of `TodoRepository`

**Rules**:
- Implements application interfaces
- Depends on domain and application layers
- Contains all I/O and side-effect logic
- Swappable in Phase II (replace with database repository)

**Example**:
```python
# infrastructure/repositories/in_memory_todo_repository.py
from src.domain.entities import Todo
from src.domain.value_objects import TodoId
from src.application.interfaces import TodoRepository

class InMemoryTodoRepository:
    def __init__(self):
        self._storage: dict[TodoId, Todo] = {}

    def add(self, todo: Todo) -> Todo:
        self._storage[todo.id] = todo
        return todo

    def get_by_id(self, todo_id: TodoId) -> Todo | None:
        return self._storage.get(todo_id)

    def list_all(self) -> list[Todo]:
        return sorted(self._storage.values(), key=lambda t: t.created_at)

    def update(self, todo: Todo) -> Todo:
        if todo.id not in self._storage:
            raise ValueError(f"Todo {todo.id} not found")
        self._storage[todo.id] = todo
        return todo

    def delete(self, todo_id: TodoId) -> bool:
        if todo_id in self._storage:
            del self._storage[todo_id]
            return True
        return False
```

#### 4. Interface Layer - CLI (`src/cli/`)

**Purpose**: Command-line interface mapping user input to use case execution.

**Components**:
- **`commands.py`**: Command definitions (add, list, update, delete, complete, exit, help)
- **`parser.py`**: Parse user input and route to commands
- **`renderer.py`**: Format output (todos list, success messages, errors)
- **`validators.py`**: Pre-validate input before calling use cases

**Rules**:
- Depends on application layer (calls use cases)
- No business logic (validation and formatting only)
- Maps string commands to use case calls
- Handles I/O (print, input)
- Translates domain exceptions to user-friendly messages

**Example**:
```python
# cli/commands.py
from src.application.use_cases.add_todo import AddTodo
from src.domain.exceptions import InvalidTodoDescription
from src.cli.renderer import Renderer

class AddCommand:
    def __init__(self, add_todo: AddTodo, renderer: Renderer):
        self.add_todo = add_todo
        self.renderer = renderer

    def execute(self, description: str) -> None:
        try:
            todo = self.add_todo.execute(description)
            self.renderer.print_success(f"✓ Added todo #{todo.id}: {todo.description}")
        except InvalidTodoDescription as e:
            self.renderer.print_error(f"✗ Error: {e}")

# cli/renderer.py
from src.domain.entities import Todo

class Renderer:
    def print_todos(self, todos: list[Todo]) -> None:
        if not todos:
            print("No todos found.")
            return

        print("\n📋 Your Todos:\n")
        for todo in todos:
            status_icon = "✓" if todo.status == TodoStatus.COMPLETED else "○"
            print(f"  {status_icon} #{todo.id}: {todo.description} [{todo.status.value}]")
        print()

    def print_success(self, message: str) -> None:
        print(f"✓ {message}")

    def print_error(self, message: str) -> None:
        print(f"✗ {message}")
```

#### 5. Composition Root (`src/main.py`)

**Purpose**: Dependency injection and application lifecycle.

**Components**:
- Initialize repository
- Create use cases with repository injection
- Create CLI commands with use case injection
- Run command loop (REPL or argument-based)

**Example**:
```python
# src/main.py
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository
from src.application.use_cases.add_todo import AddTodo
from src.application.use_cases.list_todos import ListTodos
# ... other use cases
from src.cli.commands import AddCommand, ListCommand
from src.cli.parser import CommandParser
from src.cli.renderer import Renderer

def main():
    # Dependency injection (composition root)
    repository = InMemoryTodoRepository()
    renderer = Renderer()

    # Create use cases
    add_todo = AddTodo(repository)
    list_todos = ListTodos(repository)
    # ... other use cases

    # Create CLI commands
    commands = {
        "add": AddCommand(add_todo, renderer),
        "list": ListCommand(list_todos, renderer),
        # ... other commands
    }

    parser = CommandParser(commands)

    # Command loop (REPL-style)
    print("📋 TodoZen - Phase I")
    print("Type 'help' for commands, 'exit' to quit.\n")

    while True:
        try:
            user_input = input("todozen> ").strip()
            if not user_input:
                continue

            if user_input.lower() == "exit":
                print("👋 Goodbye!")
                break

            parser.parse_and_execute(user_input)

        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            renderer.print_error(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
```

### Data Flow Example: Adding a Todo

```
User Input: "add Buy groceries"
       ↓
CLI Parser (cli/parser.py)
    → Parses command and description
       ↓
AddCommand (cli/commands.py)
    → Validates input format
    → Calls use case
       ↓
AddTodo Use Case (application/use_cases/add_todo.py)
    → Generates next ID
    → Creates Todo entity (domain/entities.py validates description)
    → Calls repository.add()
       ↓
InMemoryTodoRepository (infrastructure/repositories/)
    → Stores Todo in dict
    → Returns Todo
       ↓
AddCommand receives Todo
    → Formats success message
       ↓
Renderer (cli/renderer.py)
    → Prints: "✓ Added todo #1: Buy groceries"
```

## Phase 0: Research & Decision Documentation

### Research Tasks

1. **CLI Interface Pattern Decision**
   - Research: REPL (interactive loop) vs. argument-based (`python todo.py add "task"`)
   - Recommendation: REPL for Phase I (better UX, no shell quoting issues)
   - Rationale: Easier testing, clearer for demos, aligns with "console-only" requirement

2. **ID Generation Strategy**
   - Research: Sequential integers vs. UUIDs vs. timestamp-based
   - Recommendation: Sequential integers starting from 1
   - Rationale: Simplicity (Phase I), human-readable, easy to type in CLI

3. **Pydantic vs. Dataclasses**
   - Research: Pydantic BaseModel vs. Python dataclasses for domain entities
   - Recommendation: Pydantic BaseModel
   - Rationale: Built-in validation, serialization (for Phase II API), better error messages

4. **Testing Strategy**
   - Research: Unit vs. integration test boundaries in Clean Architecture
   - Recommendation:
     - Unit: Domain entities, use cases (with mock repository)
     - Integration: CLI commands (real repository, no mocks)
   - Rationale: Fast unit tests for logic, integration tests for user stories

### Research Output: research.md

**Decision**: Use REPL-style CLI with single-letter shortcuts (a=add, l=list, etc.) for better UX
**Decision**: Sequential integer IDs (1, 2, 3...) for simplicity and CLI usability
**Decision**: Pydantic for domain models (validation + future API serialization)
**Decision**: Repository pattern with protocol-based interface for Phase II migration
**Decision**: pytest with fixtures for dependency injection in tests

*(Full research.md will be generated in Phase 0 execution)*

## Phase 1: Design Artifacts

### 1. Data Model (data-model.md)

**Entity: Todo**

| Attribute    | Type     | Constraints                          | Description                          |
|--------------|----------|--------------------------------------|--------------------------------------|
| id           | int      | Unique, positive integer, sequential | Unique identifier                    |
| description  | str      | Non-empty, max 500 chars             | User-provided task description       |
| status       | TodoStatus | Enum: PENDING or COMPLETED          | Current todo state                   |
| created_at   | datetime | Auto-set on creation                 | Timestamp for ordering               |

**Value Objects**:
- `TodoStatus`: Enum with values `PENDING`, `COMPLETED`
- `TodoId`: Type alias for `int` (semantic clarity)

**Business Rules**:
1. Description cannot be empty or whitespace-only
2. Status can only be PENDING or COMPLETED (no other states in Phase I)
3. Completing an already-completed todo is idempotent (no error)
4. IDs are sequential and never reused within a session
5. Todos are ordered by creation time when listed

**State Transitions**:
```
[New Todo] → PENDING (initial state)
PENDING → COMPLETED (via complete command)
COMPLETED → COMPLETED (idempotent, no change)
```

*(Full data-model.md will be generated in Phase 1 execution)*

### 2. API Contracts (contracts/)

**Phase I Note**: No REST API in Phase I, but defining contracts for use cases to enable Phase II API generation.

**Use Case Contracts** (internal API):

```python
# contracts/use_case_schemas.py (for documentation and Phase II)

class AddTodoRequest:
    description: str  # Min length 1, max length 500

class AddTodoResponse:
    id: int
    description: str
    status: str  # "pending"
    created_at: str  # ISO 8601

class ListTodosResponse:
    todos: list[TodoResponse]
    count: int

class TodoResponse:
    id: int
    description: str
    status: str  # "pending" | "completed"
    created_at: str

class UpdateTodoRequest:
    id: int
    description: str

class CompleteTodoRequest:
    id: int

class DeleteTodoRequest:
    id: int

# Error responses
class ErrorResponse:
    error: str
    message: str
```

*(Full contracts/ directory with detailed schemas will be generated in Phase 1 execution)*

### 3. Setup Instructions (quickstart.md)

**Prerequisites**: Python 3.13+, UV package manager

**Setup**:
```bash
# Clone repository
git clone <repo-url>
cd TodoZen

# Checkout Phase I branch
git checkout 001-phase-01-console

# Install dependencies via UV
uv sync

# Run tests
uv run pytest --cov=src --cov-report=term-missing

# Run application
uv run python -m src.main
```

**Usage**:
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

todozen> list
📋 Your Todos:
  ○ #1: Buy groceries [pending]
```

*(Full quickstart.md will be generated in Phase 1 execution)*

## Testing Strategy

### Unit Tests (80%+ coverage target)

**Domain Layer**:
- `test_entities.py`: Todo validation, state transitions, immutability
- `test_value_objects.py`: TodoStatus enum values, TodoId type

**Application Layer**:
- `test_add_todo.py`: ID generation, repository interaction, validation errors
- `test_list_todos.py`: Empty list, ordering by created_at
- `test_update_todo.py`: Update existing, handle non-existent ID
- `test_delete_todo.py`: Delete existing, handle non-existent ID
- `test_complete_todo.py`: State transition, idempotency

**Infrastructure Layer**:
- `test_in_memory_repository.py`: CRUD operations, data isolation between tests

### Integration Tests (User Story Coverage)

**`test_cli_commands.py`**: Map directly to spec acceptance scenarios
- User Story 1: Add and view todos (3 scenarios)
- User Story 2: Mark complete (3 scenarios)
- User Story 3: Update descriptions (3 scenarios)
- User Story 4: Delete todos (3 scenarios)
- User Story 5: Exit application (2 scenarios)

**`test_app_lifecycle.py`**: App initialization, command loop, error handling

### Test Fixtures (conftest.py)

```python
@pytest.fixture
def repository():
    """Fresh in-memory repository for each test"""
    return InMemoryTodoRepository()

@pytest.fixture
def sample_todo():
    """Sample todo for testing"""
    return Todo(id=1, description="Test todo", status=TodoStatus.PENDING)

@pytest.fixture
def add_todo_use_case(repository):
    """AddTodo use case with injected repository"""
    return AddTodo(repository)
```

## Implementation Phases

### Phase 0: Research & Setup
- Create `research.md` with architecture decisions
- Initialize UV project (`pyproject.toml`)
- Set up project structure (directories)

### Phase 1: Design Documentation
- Create `data-model.md` with entity definitions
- Create `contracts/` with use case schemas
- Create `quickstart.md` with setup instructions
- Update agent context (if applicable)

### Phase 2: Tasks Generation
- Use `/sp.tasks` to generate detailed task breakdown
- Tasks organized by:
  1. Setup (project initialization, dependencies)
  2. Foundational (domain layer, repository interface)
  3. User Story 1 (Add/List - MVP)
  4. User Story 2 (Complete)
  5. User Story 3 (Update)
  6. User Story 4 (Delete)
  7. User Story 5 (Exit)
  8. Polish (CLI refinements, help text, error messages)

### Phase 3: TDD Implementation
- Use `/sp.implement` to execute tasks
- Follow Red-Green-Refactor for each task
- Integration tests run after each user story completion

## Migration Path to Phase II

**What Stays**:
- Domain layer (entities, value objects, exceptions) → reused as-is
- Application layer (use cases, interfaces) → reused as-is
- Tests (domain and application unit tests) → reused as-is

**What Changes**:
- Infrastructure: Add `SQLModelTodoRepository` implementing `TodoRepository`
- Interface: Replace `cli/` with `api/` (FastAPI controllers calling same use cases)
- New: Add `frontend/` (Next.js calling REST API)

**Migration Strategy**:
1. Repository interface already abstracts storage → drop-in database replacement
2. Pydantic models already serialize to JSON → direct API response models
3. Use case contracts match API endpoint contracts → minimal API layer code

## Quality Attributes

**Testability**:
- Clean Architecture enables isolated unit testing (mock repository, no I/O)
- Repository pattern allows testing use cases without storage
- CLI commands testable via integration tests

**Maintainability**:
- Clear layer boundaries (domain knows nothing about CLI or storage)
- Single Responsibility: each use case does one thing
- Dependency injection in composition root → easy to swap implementations

**Evolvability** (Phase II readiness):
- Repository interface → swap to database
- Use cases → reuse in API endpoints
- Domain models → serialize to JSON for API responses
- Zero business logic in CLI → no logic to migrate

**Performance**:
- In-memory dict access: O(1) for get/add/delete
- List operation: O(n log n) for sorting by created_at (acceptable for n ≤ 1,000)
- No external I/O in Phase I → predictable, fast response times

## Next Steps

1. ✅ **Phase 0 Complete**: Architecture decisions documented in this plan
2. **Generate research.md**: Run Phase 0 workflow to create detailed research document
3. **Generate data-model.md**: Run Phase 1 workflow to create entity specifications
4. **Generate quickstart.md**: Run Phase 1 workflow to create setup instructions
5. **Run `/sp.tasks`**: Generate actionable task breakdown
6. **Run `/sp.implement`**: Execute TDD implementation following task list
7. **Validate against spec**: Verify all 13 acceptance scenarios pass
8. **Phase I sign-off**: Confirm constitution compliance and success criteria met

## Architecture Decision Records (ADRs)

**ADR candidates for Phase I**:
1. **ADR-001**: Clean Architecture Layer Separation
   - **Decision**: Use Clean Architecture with domain-centric design
   - **Rationale**: Enables Phase II+ evolution without rewriting business logic
   - **Alternatives**: Simpler 2-layer (models + CLI), monolithic script
   - **Trade-offs**: More upfront structure vs. long-term maintainability

2. **ADR-002**: Repository Pattern for In-Memory Storage
   - **Decision**: Abstract storage behind repository interface even in Phase I
   - **Rationale**: Seamless Phase II database migration
   - **Alternatives**: Direct dict access in use cases
   - **Trade-offs**: Extra abstraction layer vs. future flexibility

*(Full ADRs will be created if user runs `/sp.adr` command)*

---

**Plan Status**: ✅ Complete - Ready for `/sp.tasks` execution

**Artifacts Generated**:
- This plan (plan.md)
- Pending: research.md, data-model.md, quickstart.md (Phase 1 artifacts)

**Constitution Compliance**: ✅ All Phase I standards and core principles satisfied

**Next Command**: `/sp.tasks` to generate task breakdown
