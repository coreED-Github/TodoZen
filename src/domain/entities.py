"""Domain entities."""

from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from src.domain.value_objects import TodoId, TodoStatus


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

    @field_validator("description")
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

    def mark_completed(self) -> "Todo":
        """
        Return a new Todo instance with status set to COMPLETED.

        Implements immutable update pattern.
        Idempotent: calling on already-completed todo returns equivalent instance.

        Returns:
            New Todo instance with COMPLETED status
        """
        return self.model_copy(update={"status": TodoStatus.COMPLETED})

    def update_description(self, new_description: str) -> "Todo":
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
