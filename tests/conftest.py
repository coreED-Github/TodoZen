"""Pytest fixtures for tests."""

from datetime import datetime

import pytest

from src.domain.entities import Todo
from src.domain.value_objects import TodoStatus
from src.infrastructure.repositories.in_memory_todo_repository import InMemoryTodoRepository
from src.cli.renderer import Renderer


@pytest.fixture
def repository() -> InMemoryTodoRepository:
    """Fresh in-memory repository for each test."""
    return InMemoryTodoRepository()


@pytest.fixture
def renderer() -> Renderer:
    """Renderer instance for tests."""
    return Renderer()


@pytest.fixture
def sample_todo() -> Todo:
    """Sample todo for testing."""
    return Todo(id=1, description="Test todo", status=TodoStatus.PENDING)


@pytest.fixture
def completed_todo() -> Todo:
    """Sample completed todo for testing."""
    return Todo(id=2, description="Completed task", status=TodoStatus.COMPLETED)
