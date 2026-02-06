# Todo Application Contracts

## Overview
This document defines the functional contracts for the console-based todo application. Since this is a console application without a web API, the contracts represent the function signatures and expected behaviors of the core application services.

## Domain Model Contracts

### Todo Class
```python
class Todo:
    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Creates a new Todo instance

        Args:
            id: Unique identifier for the todo
            title: Description of the todo
            completed: Whether the todo is completed (defaults to False)

        Raises:
            ValueError: If title is empty or contains only whitespace
        """

    @property
    def id(self) -> int:
        """Returns the unique identifier"""

    @property
    def title(self) -> str:
        """Returns the todo description"""

    @property
    def completed(self) -> bool:
        """Returns the completion status"""

    @title.setter
    def title(self, value: str):
        """
        Updates the title

        Args:
            value: New title for the todo

        Raises:
            ValueError: If title is empty or contains only whitespace
        """

    @completed.setter
    def completed(self, value: bool):
        """Updates the completion status"""
```

## Service Layer Contracts

### TodoService Class
```python
class TodoService:
    def __init__(self):
        """Initializes the todo service with an empty in-memory store"""

    def add_todo(self, title: str) -> Todo:
        """
        Adds a new todo to the collection

        Args:
            title: Description of the new todo

        Returns:
            The newly created Todo object with a unique ID

        Raises:
            ValueError: If title is invalid
        """

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieves all todos in the collection

        Returns:
            List of all Todo objects
        """

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieves a specific todo by its ID

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            Todo object if found, None otherwise
        """

    def update_todo(self, todo_id: int, title: str = None, completed: bool = None) -> bool:
        """
        Updates an existing todo's properties

        Args:
            todo_id: The ID of the todo to update
            title: New title (optional)
            completed: New completion status (optional)

        Returns:
            True if update successful, False if todo not found
        """

    def delete_todo(self, todo_id: int) -> bool:
        """
        Removes a todo from the collection

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if deletion successful, False if todo not found
        """

    def mark_complete(self, todo_id: int) -> bool:
        """
        Marks a todo as complete

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if marking successful, False if todo not found
        """

    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Marks a todo as incomplete

        Args:
            todo_id: The ID of the todo to mark incomplete

        Returns:
            True if marking successful, False if todo not found
        """
```

## Console Interface Contracts

### ConsoleInterface Class
```python
class ConsoleInterface:
    def __init__(self, todo_service: TodoService):
        """
        Initializes the console interface with a todo service

        Args:
            todo_service: The service to handle todo operations
        """

    def run(self):
        """
        Starts the main application loop
        Displays menu and handles user input continuously
        until the user chooses to exit
        """

    def display_menu(self):
        """Displays the main menu options to the user"""

    def handle_add_todo(self):
        """Handles the add todo workflow"""

    def handle_view_todos(self):
        """Handles displaying all todos to the user"""

    def handle_update_todo(self):
        """Handles the update todo workflow"""

    def handle_delete_todo(self):
        """Handles the delete todo workflow"""

    def handle_mark_todo(self):
        """Handles the mark todo as complete/incomplete workflow"""
```

## Expected Behaviors

### Error Handling
- All functions should handle invalid inputs gracefully
- Functions should provide clear error messages to users
- Invalid operations should not crash the application

### Data Validation
- Todo titles must not be empty or contain only whitespace
- IDs must exist when performing update/delete operations
- Input validation should occur before attempting operations

### State Management
- All data exists only in memory during application runtime
- Application restart clears all data
- State should persist only for the duration of a single session