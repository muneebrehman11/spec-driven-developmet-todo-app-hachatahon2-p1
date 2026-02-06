"""
Todo service layer managing business logic for todo operations.
"""

from typing import Dict, List, Optional
from ..models.todo import Todo


class TodoService:
    """
    Service class that manages all todo operations in memory.
    """

    def __init__(self):
        """Initializes the todo service with an empty in-memory store."""
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def add_todo(self, title: str, completed: bool = False) -> Todo:
        """
        Adds a new todo to the collection.

        Args:
            title: Description of the new todo
            completed: Whether the todo is completed (defaults to False)

        Returns:
            The newly created Todo object with a unique ID

        Raises:
            ValueError: If title is invalid
        """
        todo = Todo(id=self._next_id, title=title, completed=completed)
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieves all todos in the collection.

        Returns:
            List of all Todo objects
        """
        return list(self._todos.values())

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieves a specific todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            Todo object if found, None otherwise
        """
        return self._todos.get(todo_id)

    def update_todo(self, todo_id: int, title: str = None, completed: bool = None) -> bool:
        """
        Updates an existing todo's properties.

        Args:
            todo_id: The ID of the todo to update
            title: New title (optional)
            completed: New completion status (optional)

        Returns:
            True if update successful, False if todo not found
        """
        if todo_id not in self._todos:
            return False

        todo = self._todos[todo_id]

        if title is not None:
            todo.title = title

        if completed is not None:
            todo.completed = completed

        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Removes a todo from the collection.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deletion successful, False if todo not found
        """
        if todo_id not in self._todos:
            return False

        del self._todos[todo_id]
        return True

    def mark_complete(self, todo_id: int) -> bool:
        """
        Marks a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if marking successful, False if todo not found
        """
        if todo_id not in self._todos:
            return False

        self._todos[todo_id].completed = True
        return True

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Marks a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark incomplete

        Returns:
            True if marking successful, False if todo not found
        """
        if todo_id not in self._todos:
            return False

        self._todos[todo_id].completed = False
        return True

    def get_todos_by_status(self, completed: bool) -> List[Todo]:
        """
        Retrieves todos filtered by completion status.

        Args:
            completed: Status to filter by

        Returns:
            List of Todo objects with the specified completion status
        """
        return [todo for todo in self._todos.values() if todo.completed == completed]