# Research & Architecture Decisions: Phase I

**Feature**: Phase I - In-Memory Python Console Todo App
**Date**: 2026-01-01
**Status**: Complete

## Executive Summary

This document captures all architecture and design decisions for Phase I implementation. Each decision includes: options considered, selected approach, rationale, and trade-offs. These decisions prioritize Phase II+ evolution while maintaining Phase I simplicity.

## Decision 1: Clean Architecture with Layer Separation

**Context**: Need to choose application architecture that supports future phase transitions (web, AI, cloud) without rewriting business logic.

**Options Considered**:

1. **Monolithic Script** (single .py file)
   - Pros: Simplest possible implementation, zero abstraction overhead
   - Cons: Impossible to test in isolation, no reusability for Phase II, tight coupling

2. **Two-Layer MVC** (models + CLI)
   - Pros: Simple, familiar pattern
   - Cons: Models coupled to storage, difficult to swap CLI for API in Phase II

3. **Clean Architecture** (domain, application, infrastructure, interface)
   - Pros: Complete decoupling, testable in isolation, easy to swap layers
   - Cons: More upfront structure, additional abstraction layers

**Decision**: **Clean Architecture** with domain-centric design

**Rationale**:
- TodoZen's constitution principle **II. Incremental Evolution** requires "additive evolution" without breaking prior phases
- Phase II replaces CLI with API → Clean Architecture makes this trivial (swap interface layer)
- Phase III adds AI agents → use cases already exposed as discrete functions
- Testability: domain and application layers testable without I/O mocks
- Cost: ~10% more upfront code, 90% less refactoring in Phase II

**Alternatives Rejected**:
- Monolithic rejected: violates constitution **VI. Production-Grade Mindset**
- MVC rejected: couples business logic to interface layer, violates **IV. In-Memory First, Persistent Later** (no clear persistence abstraction)

**Trade-offs Accepted**:
- More directories and files in Phase I
- Learning curve for developers unfamiliar with Clean Architecture (mitigated: well-documented pattern)

---

## Decision 2: Repository Pattern with Protocol-Based Interface

**Context**: Need to store todos in memory for Phase I, but Phase II requires database migration.

**Options Considered**:

1. **Direct Dict Access in Use Cases**
   - Pros: Zero abstraction, simplest code
   - Cons: Use cases rewrite required for Phase II database

2. **Repository Pattern with ABC (Abstract Base Class)**
   - Pros: Clear interface, enforced implementation
   - Cons: Inheritance coupling, less Pythonic

3. **Repository Pattern with Protocol (Structural Subtyping)**
   - Pros: Duck-typing interface, no inheritance, Pythonic
   - Cons: Runtime type checking only (mypy helps)

**Decision**: **Repository Pattern with Protocol**

**Rationale**:
- Constitution **IV. In-Memory First, Persistent Later**: "Interfaces abstract storage mechanism—swap implementations without changing business logic"
- Protocol-based interfaces are Python 3.8+ best practice (PEP 544)
- Phase II migration: Add `SQLModelTodoRepository` implementing same protocol → zero use case changes
- Testability: Mock repository trivial with protocol interface

**Code Example**:
```python
from typing import Protocol
from src.domain.entities import Todo

class TodoRepository(Protocol):
    def add(self, todo: Todo) -> Todo: ...
    def list_all(self) -> list[Todo]: ...
    # ... other methods
```

**Alternatives Rejected**:
- Direct dict access rejected: violates constitution principle **II. Incremental Evolution**
- ABC rejected: unnecessary inheritance in Python, Protocol is more idiomatic

**Trade-offs Accepted**:
- Extra interface file (`application/interfaces.py`)
- Developers must understand Protocol concept (mitigated: simple, well-documented)

---

## Decision 3: REPL-Style CLI Interface

**Context**: Choose command-line interaction pattern for user input.

**Options Considered**:

1. **Argument-Based CLI** (`python todo.py add "Buy groceries"`)
   - Pros: Standard Unix pattern, scriptable
   - Cons: Shell quoting issues, poor UX for interactive use, harder to demo

2. **REPL (Read-Eval-Print Loop)** (`todozen> add Buy groceries`)
   - Pros: Better UX, no shell quoting, easier demos, natural for console app
   - Cons: Less scriptable (mitigated: can still pipe commands)

3. **Menu-Driven TUI** (numbered menu options)
   - Pros: Very user-friendly for novices
   - Cons: Slower for experienced users, more complex code

**Decision**: **REPL with Command Parser**

**Rationale**:
- Constitution **III. Simplicity & Clarity**: REPL is obvious and self-documenting
- Spec requirement: "console-based interaction only (CLI)" → REPL fits perfectly
- Better demo experience (important for multi-phase learning journey)
- Testability: easier to test REPL parser than argument parsing
- Optional shortcuts: `a` for `add`, `l` for `list` (power user friendly)

**Implementation**:
```python
while True:
    user_input = input("todozen> ").strip()
    parser.parse_and_execute(user_input)  # Delegates to CommandParser
```

**Alternatives Rejected**:
- Argument-based rejected: poor UX for Phase I "console app" requirement
- TUI rejected: over-engineering for Phase I, complexity not justified

**Trade-offs Accepted**:
- Less scriptable than pure argument-based CLI (acceptable: Phase I is interactive)
- Need to implement custom parser (mitigated: simple string splitting)

---

## Decision 4: Sequential Integer IDs

**Context**: Choose ID generation strategy for todos.

**Options Considered**:

1. **UUIDs** (e.g., `550e8400-e29b-41d4-a716-446655440000`)
   - Pros: Globally unique, no collision risk, distributed-system ready
   - Cons: Not human-readable, hard to type in CLI, overkill for Phase I

2. **Timestamp-Based IDs** (e.g., `1704124800`)
   - Pros: Sortable, unique within millisecond resolution
   - Cons: Not human-friendly, collision risk if two todos created simultaneously

3. **Sequential Integers** (1, 2, 3, ...)
   - Pros: Human-readable, easy to type (`complete 1`), simple logic
   - Cons: Not suitable for distributed systems (Phase V concern, not Phase I)

**Decision**: **Sequential Integers Starting from 1**

**Rationale**:
- Constitution **III. Simplicity & Clarity**: "Standard Python idioms, clear naming"
- CLI usability: `update 5 New description` is clearer than `update 550e8400...`
- Phase I is single-session: no persistence → no collision risk
- Phase II migration: Database auto-increment IDs match this pattern
- User stories reference IDs frequently → readability matters

**Implementation**:
```python
# In AddTodo use case
all_todos = self.repository.list_all()
next_id = max((t.id for t in all_todos), default=0) + 1
```

**Alternatives Rejected**:
- UUIDs rejected: poor CLI UX, complexity not justified for Phase I
- Timestamps rejected: not human-friendly, doesn't align with "simplicity" principle

**Trade-offs Accepted**:
- IDs reset every session (acceptable: Phase I has no persistence)
- Phase V distributed systems may need UUIDs (future decision, not premature)

---

## Decision 5: Pydantic for Domain Models

**Context**: Choose data modeling approach for `Todo` entity.

**Options Considered**:

1. **Plain Python Dataclasses** (`@dataclass`)
   - Pros: Standard library, no dependencies, simple
   - Cons: No built-in validation, manual serialization for Phase II API

2. **Pydantic BaseModel**
   - Pros: Built-in validation, JSON serialization, better error messages
   - Cons: External dependency (constitution allows Pydantic for validation)

3. **attrs** (third-party library)
   - Pros: More features than dataclasses, validation support
   - Cons: Less popular than Pydantic, not as Phase II-friendly

**Decision**: **Pydantic BaseModel**

**Rationale**:
- Constitution allows "Pydantic for validation"
- Built-in validation aligns with domain-driven design (entities enforce their own rules)
- Phase II API: Pydantic models serialize directly to JSON (`model_dump_json()`)
- Better error messages: `ValidationError` with field-level details
- Widely used in FastAPI (Phase II backend framework)

**Code Example**:
```python
from pydantic import BaseModel, Field, field_validator

class Todo(BaseModel):
    id: int
    description: str = Field(min_length=1, max_length=500)
    status: TodoStatus = TodoStatus.PENDING

    @field_validator('description')
    @classmethod
    def validate_description(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Description cannot be empty")
        return v.strip()
```

**Alternatives Rejected**:
- Dataclasses rejected: lack of validation means validation logic spreads to use cases (violates domain-driven design)
- attrs rejected: less Phase II compatibility, smaller ecosystem

**Trade-offs Accepted**:
- External dependency (Pydantic)
- Slightly slower than dataclasses (negligible for Phase I scale: <1,000 todos)

---

## Decision 6: pytest with Fixtures for Testing

**Context**: Choose testing framework and strategy.

**Options Considered**:

1. **unittest** (standard library)
   - Pros: No dependencies, built into Python
   - Cons: Verbose, class-based, less modern

2. **pytest** (third-party)
   - Pros: Concise assertions, fixtures, parametrize, excellent reporting
   - Cons: External dependency (constitution mandates pytest)

**Decision**: **pytest with Fixture-Based Dependency Injection**

**Rationale**:
- Constitution mandates pytest: "**Testing**: pytest for all tests"
- Fixtures enable Clean Architecture testing: inject repository, use cases
- Parametrized tests reduce duplication (e.g., test multiple invalid descriptions)
- Better error reporting than unittest

**Fixture Strategy**:
```python
# conftest.py
@pytest.fixture
def repository():
    return InMemoryTodoRepository()

@pytest.fixture
def add_todo_use_case(repository):
    return AddTodo(repository)  # Dependency injection

# test_add_todo.py
def test_add_todo_success(add_todo_use_case):
    todo = add_todo_use_case.execute("Buy groceries")
    assert todo.id == 1
    assert todo.description == "Buy groceries"
```

**Test Organization**:
- **Unit tests**: `tests/unit/domain/`, `tests/unit/application/`, `tests/unit/infrastructure/`
- **Integration tests**: `tests/integration/` (end-to-end CLI command tests)

**Coverage Target**: 80%+ for critical paths (domain, application, infrastructure)

**Alternatives Rejected**:
- unittest rejected: constitution mandates pytest

**Trade-offs Accepted**:
- pytest dependency (required by constitution)

---

## Decision 7: No Logging in Phase I (Revisited)

**Context**: Constitution **VI. Production-Grade Mindset** requires logging, but Phase I is console-only.

**Options Considered**:

1. **No Logging** (simple print statements)
   - Pros: Simplest, no setup required
   - Cons: Violates constitution

2. **Python logging module** (standard library)
   - Pros: Structured logs, log levels, no external dependency
   - Cons: Overkill for Phase I console app (all output goes to terminal anyway)

3. **Minimal Logging Skeleton** (logging module, but only basic setup)
   - Pros: Constitution compliance, ready for Phase II/III observability
   - Cons: Extra setup code

**Decision**: **Minimal Logging Skeleton**

**Rationale**:
- Constitution **VI. Production-Grade Mindset**: "Logging with consistent levels (DEBUG, INFO, WARN, ERROR)"
- Phase I logs to console (stdout) → minimal impact on UX
- Phase II: same logging setup writes to files/centralized system
- Example: `logger.info(f"Todo {todo.id} created")` in use cases

**Implementation**:
```python
# src/main.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# In use cases
logger.info(f"AddTodo: Created todo with ID {todo.id}")
```

**Alternatives Rejected**:
- No logging rejected: violates constitution
- Complex logging rejected: over-engineering for Phase I

**Trade-offs Accepted**:
- Extra boilerplate for logging setup (minimal, ~5 lines in main.py)

---

## Decision 8: Type Hints with mypy Validation

**Context**: Constitution **VI. Production-Grade Mindset** mandates type hints with mypy validation.

**Options Considered**:

1. **No Type Hints** (pure Python 3.13)
   - Pros: Less verbose
   - Cons: Violates constitution, error-prone

2. **Type Hints without mypy**
   - Pros: Self-documenting code
   - Cons: No enforcement, violates constitution

3. **Type Hints + mypy in CI**
   - Pros: Type safety, enforced in code review
   - Cons: Extra setup (acceptable per constitution)

**Decision**: **Type Hints + mypy Validation**

**Rationale**:
- Constitution: "Type hints mandatory for Python (mypy validation)"
- Clean Architecture benefits from explicit interfaces (Protocol types)
- Phase II TypeScript: matching type philosophy across languages

**Implementation**:
- All function signatures: return types and parameter types
- Pydantic models provide runtime validation + static types
- mypy strict mode in CI/pre-commit hook

**Alternatives Rejected**:
- No type hints rejected: violates constitution

**Trade-offs Accepted**:
- Slightly more verbose code (benefits outweigh costs)
- mypy setup and CI integration (one-time cost)

---

## Decision 9: Black + isort for Code Formatting

**Context**: Constitution **VI. Production-Grade Mindset**: "Code style automated (Black for Python)"

**Options Considered**:

1. **Manual formatting** (PEP 8 guidelines)
   - Pros: No dependencies
   - Cons: Inconsistent, violates constitution

2. **Black + isort**
   - Pros: Zero-config, deterministic, constitution-compliant
   - Cons: Opinionated (acceptable: removes debates)

**Decision**: **Black + isort**

**Rationale**:
- Constitution mandates Black
- isort complements Black (import sorting)
- Consistency across all phases

**Setup**:
```toml
# pyproject.toml
[tool.black]
line-length = 100

[tool.isort]
profile = "black"
```

**Alternatives Rejected**:
- Manual formatting rejected: violates constitution

**Trade-offs Accepted**:
- Opinionated formatting (acceptable: reduces bikeshedding)

---

## Decision 10: UV for Dependency Management

**Context**: User specified "Python + UV" in constraints.

**Options Considered**:

1. **pip + requirements.txt**
   - Pros: Standard, familiar
   - Cons: Slower, no lockfile, manual venv management

2. **Poetry**
   - Pros: Mature, lockfile support
   - Cons: Not specified by user

3. **UV** (Astral's fast package manager)
   - Pros: Extremely fast, lockfile (`uv.lock`), user-specified
   - Cons: Newer tool (less mature, but growing fast)

**Decision**: **UV**

**Rationale**:
- User explicitly specified "Python + UV"
- Fast dependency resolution (10-100x faster than pip)
- Modern lockfile support (`uv.lock`)
- Compatible with `pyproject.toml` (PEP 621)

**Setup**:
```bash
# Install dependencies
uv sync

# Run app
uv run python -m src.main

# Run tests
uv run pytest
```

**Alternatives Rejected**:
- pip rejected: slower, user specified UV
- Poetry rejected: user specified UV

**Trade-offs Accepted**:
- Newer tool (acceptable: stable and well-maintained)

---

## Summary: Architecture Stack

| Layer              | Technology       | Rationale                              |
|--------------------|------------------|----------------------------------------|
| **Architecture**   | Clean Arch       | Phase II+ evolution without rewrite    |
| **Domain Models**  | Pydantic         | Validation + Phase II API serialization|
| **Storage**        | In-memory dict   | Phase I requirement, repository pattern|
| **CLI**            | REPL             | Better UX, easier demos                |
| **Testing**        | pytest           | Constitution mandate, fixture support  |
| **Type Checking**  | mypy             | Constitution mandate, type safety      |
| **Formatting**     | Black + isort    | Constitution mandate, consistency      |
| **Package Mgmt**   | UV               | User specification, fast               |
| **IDs**            | Sequential ints  | CLI usability, simplicity              |
| **Logging**        | Python logging   | Constitution compliance, Phase II prep |

---

## Next Steps

1. ✅ **Research Complete**: All architecture decisions documented
2. **Create data-model.md**: Detailed entity and value object specifications
3. **Create quickstart.md**: Setup and usage instructions
4. **Generate tasks.md**: Detailed task breakdown via `/sp.tasks`
5. **Implement**: Execute TDD implementation via `/sp.implement`

---

**Status**: ✅ **Complete**
**Review Date**: 2026-01-01
**Approved By**: Architecture aligns with TodoZen Constitution v1.0.0
