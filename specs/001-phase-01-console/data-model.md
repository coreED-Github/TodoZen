# Data Model: Phase I - In-Memory Python Console Todo App

**Feature**: Phase I Console Todo App
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the domain entities, value objects, and business rules for Phase I. The data model is designed to be:
- **Phase II compatible**: Pydantic models serialize to JSON for REST API
- **Testable**: Clear validation rules and state transitions
- **Simple**: Minimal complexity for Phase I requirements

## Entities

### Todo

**Description**: Represents a single task item in the todo list.

**Attributes**:

| Attribute    | Type         | Required | Default          | Constraints                     | Description                          |
|--------------|--------------|----------|------------------|---------------------------------|--------------------------------------|
| `id`         | `TodoId`     | Yes      | Generated        | Unique, positive integer        | Unique identifier for the todo       |
| `description`| `str`        | Yes      | None             | Non-empty, max 500 characters   | User-provided task description       |
| `status`     | `TodoStatus` | Yes      | `PENDING`        | Enum: PENDING or COMPLETED      | Current state of the todo            |
| `created_at` | `datetime`   | Yes      | Auto-generated   | ISO 8601 timestamp              | Timestamp when todo was created      |

**Business Rules**:

1. **Description Validation**:
   - MUST NOT be empty or whitespace-only
   - MUST NOT exceed 500 characters
   - Leading/trailing whitespace is automatically trimmed

2. **ID Uniqueness**:
   - IDs are sequential integers starting from 1
   - IDs are unique within a session
   - IDs are never reused (even if todo deleted)

3. **Status Transitions**:
   - New todos always start with status `PENDING`
   - Status can transition from `PENDING` → `COMPLETED`
   - Completing an already-completed todo is idempotent (no error)
   - No transition from `COMPLETED` → `PENDING` in Phase I (no "uncomplete" operation)

4. **Immutability**:
   - Todos should be treated as immutable where possible
   - Updates create new instances rather than mutating in place
   - Exception: Repository updates (implementation detail)

5. **Ordering**:
   - When listing todos, they are ordered by `created_at` (oldest first)
   - This ensures stable ordering across sessions

**Pydantic Model Definition**:

```python
from datetime import datetime
from pydantic import BaseModel, Field, field_validator
from src.domain.value_objects import TodoStatus, TodoId

class Todo(BaseModel):
    """
    Domain entity representing a todo item.

    Enforces business rules through Pydantic validation:
    - Non-empty description
    - Valid status enum
    - Automatic timestamp on creation
    """

    id: TodoId
    description: str = Field(min_length=1, max_length=500)
    status: TodoStatus = TodoStatus.PENDING
    created_at: datetime = Field(default_factory=datetime.now)

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: str) -> str:
        """
        Validate and clean description.

        Rules:
        - Cannot be empty or whitespace-only
        - Trim leading/trailing whitespace

        Raises:
            ValueError: If description is empty after stripping
        """
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Description cannot be empty or whitespace-only")
        return cleaned

    def mark_completed(self) -> 'Todo':
        """
        Return a new Todo instance with status set to COMPLETED.

        Implements immutable update pattern.
        Idempotent: calling on already-completed todo returns equivalent instance.

        Returns:
            New Todo instance with COMPLETED status
        """
        return self.model_copy(update={"status": TodoStatus.COMPLETED})

    def update_description(self, new_description: str) -> 'Todo':
        """
        Return a new Todo instance with updated description.

        Validation occurs automatically through Pydantic.

        Args:
            new_description: New description text

        Returns:
            New Todo instance with updated description

        Raises:
            ValueError: If new_description fails validation
        """
        return self.model_copy(update={"description": new_description})
```

**State Diagram**:

```
┌─────────┐
│   New   │
│  Todo   │
└────┬────┘
     │
     ▼
┌─────────┐       mark_completed()       ┌───────────┐
│ PENDING ├──────────────────────────────► COMPLETED │
└─────────┘                               └─────┬─────┘
                                                │
                                                │ mark_completed()
                                                │ (idempotent)
                                                ▼
                                          ┌───────────┐
                                          │ COMPLETED │
                                          └───────────┘
```

**Examples**:

```python
# Create new todo (validation happens automatically)
todo = Todo(id=1, description="Buy groceries")
assert todo.status == TodoStatus.PENDING
assert todo.description == "Buy groceries"

# Invalid todo (raises ValidationError)
try:
    todo = Todo(id=2, description="   ")  # Whitespace-only
except ValueError as e:
    print(e)  # "Description cannot be empty or whitespace-only"

# Mark complete (immutable pattern)
completed_todo = todo.mark_completed()
assert completed_todo.status == TodoStatus.COMPLETED
assert completed_todo.id == todo.id  # Same ID, different instance

# Idempotent complete
still_completed = completed_todo.mark_completed()
assert still_completed.status == TodoStatus.COMPLETED
```

---

## Value Objects

### TodoStatus

**Description**: Enumeration of valid todo states.

**Type**: Python `Enum` (string values)

**Values**:

| Value       | String Representation | Description                       |
|-------------|-----------------------|-----------------------------------|
| `PENDING`   | `"pending"`           | Todo not yet completed            |
| `COMPLETED` | `"completed"`         | Todo marked as done               |

**Definition**:

```python
from enum import Enum

class TodoStatus(str, Enum):
    """
    Enumeration of valid todo states.

    Inherits from str to enable JSON serialization for Phase II API.
    """
    PENDING = "pending"
    COMPLETED = "completed"
```

**Usage**:

```python
# In domain models
todo.status = TodoStatus.PENDING

# String comparison (useful for CLI)
if todo.status == TodoStatus.COMPLETED:
    print("✓ Completed")

# Serialization (Phase II compatibility)
status_str = todo.status.value  # "pending" or "completed"
```

**Design Rationale**:
- String-based enum for JSON serialization compatibility
- Explicit values prevent magic strings throughout codebase
- Type-safe: mypy catches invalid status assignments

---

### TodoId

**Description**: Type alias for todo identifiers.

**Type**: `int` (alias for semantic clarity)

**Definition**:

```python
from typing import NewType

TodoId = int  # Type alias for clarity
# Future: Could use NewType(TodoId, int) for stricter typing
```

**Constraints**:
- Must be positive integer (≥ 1)
- Must be unique within repository

**Usage**:

```python
def get_todo_by_id(self, todo_id: TodoId) -> Todo | None:
    return self._storage.get(todo_id)
```

**Design Rationale**:
- Type alias provides semantic clarity (`TodoId` vs. generic `int`)
- Phase I: simple integers for CLI usability
- Phase II: can migrate to UUIDs if needed (type alias eases migration)
- No runtime overhead (compiled to `int`)

---

## Domain Exceptions

### TodoNotFoundError

**Description**: Raised when attempting to operate on a non-existent todo.

**Definition**:

```python
class TodoNotFoundError(Exception):
    """Raised when a todo with the specified ID does not exist."""

    def __init__(self, todo_id: TodoId):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")
```

**Usage**:

```python
# In repository or use case
todo = self.repository.get_by_id(todo_id)
if todo is None:
    raise TodoNotFoundError(todo_id)

# In CLI layer
try:
    use_case.execute(todo_id)
except TodoNotFoundError as e:
    print(f"✗ Error: {e}")
```

---

### InvalidTodoDescriptionError

**Description**: Raised when todo description fails validation.

**Definition**:

```python
class InvalidTodoDescriptionError(ValueError):
    """Raised when todo description is invalid (empty, too long, etc.)."""

    def __init__(self, description: str, reason: str):
        self.description = description
        self.reason = reason
        super().__init__(f"Invalid description '{description}': {reason}")
```

**Usage**:

```python
# Pydantic validation automatically raises this
try:
    todo = Todo(id=1, description="   ")
except ValueError as e:
    # Pydantic raises ValueError, can wrap in custom exception if needed
    pass
```

---

## Repository Interface

**Description**: Abstract interface for todo storage operations.

**Type**: Python `Protocol` (structural subtyping)

**Definition**:

```python
from typing import Protocol
from src.domain.entities import Todo
from src.domain.value_objects import TodoId

class TodoRepository(Protocol):
    """
    Abstract interface for todo storage operations.

    Phase I: Implemented by InMemoryTodoRepository
    Phase II: Implemented by SQLModelTodoRepository (database)

    All methods should be deterministic and thread-safe (Phase I: single-threaded).
    """

    def add(self, todo: Todo) -> Todo:
        """
        Persist a new todo.

        Args:
            todo: Todo entity to persist

        Returns:
            The persisted todo (may include generated fields)

        Raises:
            ValueError: If todo with same ID already exists
        """
        ...

    def get_by_id(self, todo_id: TodoId) -> Todo | None:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id: Unique identifier of the todo

        Returns:
            Todo if found, None otherwise
        """
        ...

    def list_all(self) -> list[Todo]:
        """
        Retrieve all todos, ordered by creation time (oldest first).

        Returns:
            List of all todos (empty list if none exist)
        """
        ...

    def update(self, todo: Todo) -> Todo:
        """
        Update an existing todo.

        Args:
            todo: Todo entity with updated fields

        Returns:
            The updated todo

        Raises:
            TodoNotFoundError: If todo does not exist
        """
        ...

    def delete(self, todo_id: TodoId) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: Unique identifier of the todo to delete

        Returns:
            True if todo was deleted, False if todo did not exist
        """
        ...
```

**Implementation Note**: Phase I uses in-memory dict, Phase II swaps to SQLModel/Neon DB.

---

## Data Flow Example

**Scenario**: User adds a new todo via CLI

```
1. User Input:
   "add Buy groceries"

2. CLI Layer (src/cli/parser.py):
   - Parses command: action="add", args=["Buy", "groceries"]
   - Joins args: description="Buy groceries"

3. AddTodo Use Case (src/application/use_cases/add_todo.py):
   - Calls repository.list_all() to get existing todos
   - Generates next ID: max(existing_ids) + 1 = 1
   - Creates Todo entity: Todo(id=1, description="Buy groceries")
     - Pydantic validates description (non-empty, ≤500 chars)
     - Sets status=PENDING (default)
     - Sets created_at=datetime.now() (default)
   - Calls repository.add(todo)

4. InMemoryTodoRepository (src/infrastructure/repositories/):
   - Stores todo in dict: self._storage[1] = todo
   - Returns todo

5. CLI Layer (src/cli/commands.py):
   - Receives todo from use case
   - Formats success message: "✓ Added todo #1: Buy groceries"
   - Prints to console

6. User sees output:
   "✓ Added todo #1: Buy groceries"
```

---

## Phase II Migration Plan

**What Stays the Same**:
- `Todo` entity definition (Pydantic model serializes to JSON)
- `TodoStatus` enum (string values map to database enum type)
- `TodoRepository` protocol interface
- Domain exceptions

**What Changes**:
- **Repository Implementation**: Add `SQLModelTodoRepository`
  ```python
  class SQLModelTodoRepository:
      def add(self, todo: Todo) -> Todo:
          db_todo = TodoModel(**todo.model_dump())  # Pydantic → SQLModel
          session.add(db_todo)
          session.commit()
          return Todo(**db_todo.dict())  # SQLModel → Pydantic
  ```

- **ID Generation**: Move from use case to database auto-increment
  ```sql
  CREATE TABLE todos (
      id SERIAL PRIMARY KEY,  -- Auto-increment
      description VARCHAR(500) NOT NULL,
      status todo_status NOT NULL DEFAULT 'pending',
      created_at TIMESTAMP NOT NULL DEFAULT NOW()
  );
  ```

**Migration Effort**: ~1 day (add new repository, update composition root)

---

## Validation Matrix

| Field        | Validation Rule                  | Error Message                               |
|--------------|----------------------------------|---------------------------------------------|
| `id`         | Positive integer, unique         | "Todo ID must be positive" / "ID collision" |
| `description`| Non-empty after trim, ≤500 chars | "Description cannot be empty"               |
| `description`| Max 500 characters               | "Description too long (max 500 chars)"      |
| `status`     | Must be TodoStatus enum value    | "Invalid status: must be pending/completed" |
| `created_at` | Valid datetime                   | "Invalid timestamp"                         |

---

## Test Data Examples

**Valid Todos**:

```python
# Minimal valid todo
Todo(id=1, description="Test")

# Todo with longer description
Todo(id=2, description="Write comprehensive unit tests for domain layer")

# Completed todo
Todo(id=3, description="Deploy Phase I", status=TodoStatus.COMPLETED)
```

**Invalid Todos** (raise ValidationError):

```python
# Empty description
Todo(id=1, description="")  # ValueError

# Whitespace-only description
Todo(id=2, description="   ")  # ValueError

# Description too long
Todo(id=3, description="x" * 501)  # ValueError
```

---

**Status**: ✅ Complete
**Next Steps**: Create `quickstart.md`, then `/sp.tasks`
