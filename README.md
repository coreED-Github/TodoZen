# TodoZen - Phase I: In-Memory Python Console Todo App

**Status**: Phase I Implementation
**Architecture**: Clean Architecture (Domain → Application → Infrastructure → CLI)
**Branch**: `001-phase-01-console`

## Overview

TodoZen is a multi-phase todo application demonstrating the evolution from a simple console app to a cloud-native AI-powered system. Phase I implements a command-line todo manager using Clean Architecture principles with in-memory storage.

## Phase I Features

- ✅ Add todos with descriptions
- ✅ List all todos with IDs and statuses
- ✅ Mark todos as complete
- ✅ Update todo descriptions
- ✅ Delete todos
- ✅ Clean exit handling

## Architecture

```
src/
├── domain/           # Business entities and rules (Todo, TodoStatus)
├── application/      # Use cases (AddTodo, ListTodos, CompleteTodo, etc.)
├── infrastructure/   # Storage implementation (InMemoryTodoRepository)
├── cli/              # Command-line interface (commands, parser, renderer)
└── main.py           # Composition root and REPL loop
```

## Quick Start

### Prerequisites

- Python 3.13+
- UV package manager ([install](https://docs.astral.sh/uv/getting-started/installation/))

### Installation

```bash
# Clone and navigate to repository
git checkout 001-phase-01-console

# Install dependencies
uv sync

# Run tests
uv run pytest --cov=src --cov-report=term-missing

# Run application
uv run python -m src.main
```

### Usage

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

todozen> complete 1
✓ Marked todo #1 as completed

todozen> exit
👋 Goodbye!
```

## Development

### Running Tests

```bash
# All tests with coverage
uv run pytest --cov=src --cov-report=term-missing

# Unit tests only
uv run pytest tests/unit/

# Integration tests only
uv run pytest tests/integration/

# Specific test file
uv run pytest tests/unit/domain/test_entities.py
```

### Code Quality

```bash
# Type checking
uv run mypy src/

# Code formatting
uv run black src/ tests/

# Import sorting
uv run isort src/ tests/

# Run all checks
uv run black --check src/ tests/ && \
uv run isort --check src/ tests/ && \
uv run mypy src/ && \
uv run pytest --cov=src --cov-report=term-missing
```

## Design Principles (from TodoZen Constitution)

1. **Correctness First**: TDD mandatory, 80%+ test coverage
2. **Incremental Evolution**: Repository pattern enables Phase II database migration
3. **Simplicity & Clarity**: Standard Python idioms, Clean Architecture
4. **In-Memory First**: Pure in-memory storage, no premature persistence
5. **AI-Native Readiness**: Use cases designed as discrete functions for Phase III
6. **Production-Grade**: Type hints, logging, error handling from day one
7. **Test-First Development**: Red-Green-Refactor cycle enforced

## Project Structure

```
TodoZen/
├── src/
│   ├── domain/              # Business logic (entities, value objects, exceptions)
│   ├── application/         # Use cases and repository interface
│   ├── infrastructure/      # Storage implementation
│   ├── cli/                 # Command-line interface
│   └── main.py              # Application entry point
├── tests/
│   ├── unit/                # Isolated unit tests
│   ├── integration/         # End-to-end CLI tests
│   └── conftest.py          # Pytest fixtures
├── specs/001-phase-01-console/
│   ├── spec.md              # Feature specification
│   ├── plan.md              # Implementation plan
│   ├── tasks.md             # Task breakdown
│   ├── research.md          # Architecture decisions
│   ├── data-model.md        # Domain model specification
│   └── quickstart.md        # Setup and usage guide
├── pyproject.toml           # Project configuration
└── README.md                # This file
```

## Testing Strategy

- **Unit Tests**: Domain entities, use cases, repository (with mocks)
- **Integration Tests**: CLI commands end-to-end (real components)
- **Target Coverage**: 80%+ for critical paths
- **TDD Approach**: Tests written before implementation

## Next Phases

- **Phase II**: Full-stack web app (Next.js, FastAPI, SQLModel, Neon DB)
- **Phase III**: AI-powered chatbot (OpenAI ChatKit, Agents SDK)
- **Phase IV**: Local Kubernetes deployment (Docker, Minikube, Helm)
- **Phase V**: Cloud deployment (Kafka, Dapr, DigitalOcean DOKS)

## License

MIT License - See constitution for governance and compliance requirements.

## Documentation

- [Constitution](../.specify/memory/constitution.md) - Project principles and standards
- [Specification](./specs/001-phase-01-console/spec.md) - Feature requirements
- [Implementation Plan](./specs/001-phase-01-console/plan.md) - Architecture and design
- [Task Breakdown](./specs/001-phase-01-console/tasks.md) - Detailed task list

---

**Phase I Status**: ✅ Complete | **Branch**: `001-phase-01-console` | **Version**: 0.1.0
