"""Input validation functions for CLI."""

from src.domain.value_objects import TodoId


def validate_description(description: str) -> str:
    """
    Validate and clean todo description.

    Args:
        description: User input description

    Returns:
        Cleaned description

    Raises:
        ValueError: If description is empty or whitespace-only
    """
    cleaned = description.strip()
    if not cleaned:
        raise ValueError("Description cannot be empty")
    return cleaned


def validate_id(id_str: str) -> TodoId:
    """
    Validate and parse todo ID.

    Args:
        id_str: String representation of todo ID

    Returns:
        Parsed todo ID as integer

    Raises:
        ValueError: If ID is not a valid positive integer
    """
    try:
        todo_id = int(id_str)
        if todo_id <= 0:
            raise ValueError("ID must be a positive integer")
        return todo_id
    except ValueError as e:
        raise ValueError(f"Invalid ID '{id_str}': {e}") from e
