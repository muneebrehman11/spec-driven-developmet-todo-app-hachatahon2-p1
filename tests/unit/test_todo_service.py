"""
Unit tests for the TodoService.
"""

import pytest
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService
from src.models.todo import Todo


class TestTodoService:
    def test_initial_state_is_empty(self):
        """Test that the service starts with an empty collection."""
        service = TodoService()

        todos = service.get_all_todos()

        assert len(todos) == 0

    def test_add_todo_creates_new_todo(self):
        """Test adding a new todo."""
        service = TodoService()

        todo = service.add_todo("Test todo")

        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False

    def test_add_todo_increments_id(self):
        """Test that IDs are incremented for each new todo."""
        service = TodoService()

        first_todo = service.add_todo("First todo")
        second_todo = service.add_todo("Second todo")

        assert first_todo.id == 1
        assert second_todo.id == 2

    def test_add_todo_validation_error_propagation(self):
        """Test that validation errors from Todo constructor propagate through service."""
        service = TodoService()

        with pytest.raises(ValueError):
            service.add_todo("")  # Empty title should raise ValueError

    def test_get_all_todos_returns_all_added_todos(self):
        """Test retrieving all todos."""
        service = TodoService()
        service.add_todo("First todo")
        service.add_todo("Second todo")

        todos = service.get_all_todos()

        assert len(todos) == 2

    def test_get_todo_by_id_returns_correct_todo(self):
        """Test retrieving a todo by ID."""
        service = TodoService()
        added_todo = service.add_todo("Test todo")

        retrieved_todo = service.get_todo_by_id(added_todo.id)

        assert retrieved_todo is not None
        assert retrieved_todo.id == added_todo.id
        assert retrieved_todo.title == added_todo.title

    def test_get_todo_by_id_returns_none_for_nonexistent_id(self):
        """Test retrieving a non-existent todo by ID."""
        service = TodoService()

        retrieved_todo = service.get_todo_by_id(999)

        assert retrieved_todo is None

    def test_update_todo_updates_title(self):
        """Test updating a todo's title."""
        service = TodoService()
        todo = service.add_todo("Original title")

        result = service.update_todo(todo.id, title="Updated title")

        assert result is True
        assert service.get_todo_by_id(todo.id).title == "Updated title"

    def test_update_todo_updates_completion_status(self):
        """Test updating a todo's completion status."""
        service = TodoService()
        todo = service.add_todo("Test todo", completed=False)

        result = service.update_todo(todo.id, completed=True)

        assert result is True
        assert service.get_todo_by_id(todo.id).completed is True

    def test_update_todo_updates_both_fields(self):
        """Test updating both title and completion status."""
        service = TodoService()
        todo = service.add_todo("Original title", completed=False)

        result = service.update_todo(todo.id, title="New title", completed=True)

        assert result is True
        updated_todo = service.get_todo_by_id(todo.id)
        assert updated_todo.title == "New title"
        assert updated_todo.completed is True

    def test_update_todo_returns_false_for_nonexistent_id(self):
        """Test that updating a non-existent todo returns False."""
        service = TodoService()

        result = service.update_todo(999, title="New title")

        assert result is False

    def test_delete_todo_removes_todo(self):
        """Test deleting a todo."""
        service = TodoService()
        todo = service.add_todo("Test todo")

        result = service.delete_todo(todo.id)

        assert result is True
        assert service.get_todo_by_id(todo.id) is None
        assert len(service.get_all_todos()) == 0

    def test_delete_todo_returns_false_for_nonexistent_id(self):
        """Test that deleting a non-existent todo returns False."""
        service = TodoService()

        result = service.delete_todo(999)

        assert result is False

    def test_mark_complete_marks_todo_as_completed(self):
        """Test marking a todo as complete."""
        service = TodoService()
        todo = service.add_todo("Test todo", completed=False)

        result = service.mark_complete(todo.id)

        assert result is True
        assert service.get_todo_by_id(todo.id).completed is True

    def test_mark_incomplete_marks_todo_as_incomplete(self):
        """Test marking a todo as incomplete."""
        service = TodoService()
        todo = service.add_todo("Test todo", completed=True)

        result = service.mark_incomplete(todo.id)

        assert result is True
        assert service.get_todo_by_id(todo.id).completed is False

    def test_mark_complete_returns_false_for_nonexistent_id(self):
        """Test that marking complete on a non-existent todo returns False."""
        service = TodoService()

        result = service.mark_complete(999)

        assert result is False

    def test_mark_incomplete_returns_false_for_nonexistent_id(self):
        """Test that marking incomplete on a non-existent todo returns False."""
        service = TodoService()

        result = service.mark_incomplete(999)

        assert result is False

    def test_get_todos_by_status_filters_correctly(self):
        """Test filtering todos by completion status."""
        service = TodoService()
        incomplete_todo = service.add_todo("Incomplete todo", completed=False)
        completed_todo = service.add_todo("Completed todo", completed=True)

        incomplete_todos = service.get_todos_by_status(completed=False)
        completed_todos = service.get_todos_by_status(completed=True)

        assert len(incomplete_todos) == 1
        assert len(completed_todos) == 1
        assert incomplete_todos[0].id == incomplete_todo.id
        assert completed_todos[0].id == completed_todo.id