"""Value objects for the domain layer."""

from enum import Enum

# Type alias for Todo IDs (semantic clarity)
TodoId = int


class TodoStatus(str, Enum):
    """
    Enumeration of valid todo states.

    Inherits from str to enable JSON serialization for Phase II API.
    """

    PENDING = "pending"
    COMPLETED = "completed"
