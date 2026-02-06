"""
Unit tests for the Todo model.
"""

import pytest
import sys
import os
from datetime import datetime
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.todo import Todo


class TestTodo:
    def test_create_todo_with_valid_data(self):
        """Test creating a todo with valid data."""
        todo = Todo(id=1, title="Test todo", completed=False)

        assert todo.id == 1
        assert todo.title == "Test todo"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)

    def test_create_todo_sets_default_completed_to_false(self):
        """Test that completed defaults to False."""
        todo = Todo(id=1, title="Test todo")

        assert todo.completed is False

    def test_create_todo_with_completed_true(self):
        """Test creating a todo with completed=True."""
        todo = Todo(id=1, title="Test todo", completed=True)

        assert todo.completed is True

    def test_create_todo_raises_error_for_empty_title(self):
        """Test that creating a todo with empty title raises ValueError."""
        with pytest.raises(ValueError, match="cannot be empty"):
            Todo(id=1, title="")

    def test_create_todo_raises_error_for_whitespace_only_title(self):
        """Test that creating a todo with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="contain only whitespace"):
            Todo(id=1, title="   ")

    def test_create_todo_raises_error_for_long_title(self):
        """Test that creating a todo with title exceeding 500 chars raises ValueError."""
        long_title = "x" * 501
        with pytest.raises(ValueError, match="cannot exceed 500 characters"):
            Todo(id=1, title=long_title)

    def test_update_title(self):
        """Test updating todo title."""
        todo = Todo(id=1, title="Original title")

        todo.title = "Updated title"

        assert todo.title == "Updated title"

    def test_update_title_trims_whitespace(self):
        """Test that updating title trims whitespace."""
        todo = Todo(id=1, title="Original title")

        todo.title = "  Trimmed title  "

        assert todo.title == "Trimmed title"

    def test_update_title_raises_error_for_empty_title(self):
        """Test that updating to empty title raises ValueError."""
        todo = Todo(id=1, title="Original title")

        with pytest.raises(ValueError, match="cannot be empty"):
            todo.title = ""

    def test_update_title_raises_error_for_whitespace_only_title(self):
        """Test that updating to whitespace-only title raises ValueError."""
        todo = Todo(id=1, title="Original title")

        with pytest.raises(ValueError, match="contain only whitespace"):
            todo.title = "   "

    def test_update_title_raises_error_for_long_title(self):
        """Test that updating to title exceeding 500 chars raises ValueError."""
        todo = Todo(id=1, title="Original title")
        long_title = "x" * 501

        with pytest.raises(ValueError, match="cannot exceed 500 characters"):
            todo.title = long_title

    def test_update_completed_status(self):
        """Test updating completed status."""
        todo = Todo(id=1, title="Test todo", completed=False)

        todo.completed = True

        assert todo.completed is True

    def test_repr_method(self):
        """Test string representation of Todo."""
        todo = Todo(id=1, title="Test todo", completed=True)

        repr_str = repr(todo)

        assert "Todo(id=1, title='Test todo', completed=True)" in repr_str

    def test_eq_method_same_todos(self):
        """Test equality comparison for same todos."""
        todo1 = Todo(id=1, title="Test todo", completed=True)
        todo2 = Todo(id=1, title="Test todo", completed=True)

        assert todo1 == todo2

    def test_eq_method_different_todos(self):
        """Test equality comparison for different todos."""
        todo1 = Todo(id=1, title="Test todo 1", completed=True)
        todo2 = Todo(id=2, title="Test todo 2", completed=False)

        assert todo1 != todo2

    def test_eq_method_different_types(self):
        """Test equality comparison with non-Todo objects."""
        todo = Todo(id=1, title="Test todo")

        assert todo != "not a todo"
        assert todo != 123