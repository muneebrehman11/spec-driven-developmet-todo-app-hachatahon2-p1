"""
Todo domain model representing a single todo item.
"""

from datetime import datetime
from typing import Optional


class Todo:
    """
    Represents a single todo item with id, title, completion status, and creation timestamp.
    """

    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Create a new Todo instance.

        Args:
            id: Unique identifier for the todo
            title: Description of the todo
            completed: Whether the todo is completed (defaults to False)

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty or contain only whitespace")

        if len(title) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")

        self._id = id
        self._title = title.strip()
        self._completed = completed
        self._created_at = datetime.now()

    @property
    def id(self) -> int:
        """Returns the unique identifier."""
        return self._id

    @property
    def title(self) -> str:
        """Returns the todo description."""
        return self._title

    @property
    def completed(self) -> bool:
        """Returns the completion status."""
        return self._completed

    @property
    def created_at(self) -> datetime:
        """Returns the creation timestamp."""
        return self._created_at

    @title.setter
    def title(self, value: str):
        """
        Updates the title.

        Args:
            value: New title for the todo

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not value or not value.strip():
            raise ValueError("Todo title cannot be empty or contain only whitespace")

        if len(value) > 500:
            raise ValueError("Todo title cannot exceed 500 characters")

        self._title = value.strip()

    @completed.setter
    def completed(self, value: bool):
        """Updates the completion status."""
        self._completed = bool(value)

    def __repr__(self) -> str:
        """String representation of the Todo."""
        return f"Todo(id={self._id}, title='{self._title}', completed={self._completed})"

    def __eq__(self, other) -> bool:
        """Check equality with another Todo."""
        if not isinstance(other, Todo):
            return False
        return (
            self.id == other.id
            and self.title == other.title
            and self.completed == other.completed
        )