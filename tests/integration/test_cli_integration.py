"""
Integration tests for the CLI application.
"""

import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from unittest.mock import patch
from io import StringIO
from src.services.todo_service import TodoService
from src.cli.interface import ConsoleInterface


class TestCLIIntegration:
    def test_full_workflow_add_view_update_delete(self):
        """Test the complete workflow: add, view, update, delete."""
        service = TodoService()
        interface = ConsoleInterface(service)

        # Add a todo
        with patch('builtins.input', side_effect=['Test todo']):
            interface.handle_add_todo()

        # Verify the todo was added
        todos = service.get_all_todos()
        assert len(todos) == 1
        assert todos[0].title == "Test todo"

        # View the todos
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            interface.handle_view_todos()
            output = mock_stdout.getvalue()

        # Verify the output contains the added todo
        assert "Test todo" in output
        assert "[ ]" in output  # Should be incomplete by default

        # Update the todo
        todo_id = todos[0].id
        with patch('builtins.input', side_effect=[str(todo_id), 'Updated test todo']):
            interface.handle_update_todo()

        # Verify the todo was updated
        updated_todo = service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo.title == "Updated test todo"

        # Mark as complete
        with patch('builtins.input', side_effect=[str(todo_id), 'y']):  # Confirm marking as complete
            interface.handle_mark_todo()

        # Verify the todo is marked as complete
        completed_todo = service.get_todo_by_id(todo_id)
        assert completed_todo is not None
        assert completed_todo.completed is True

        # Delete the todo
        with patch('builtins.input', side_effect=[str(todo_id), 'y']):  # Confirm deletion
            interface.handle_delete_todo()

        # Verify the todo was deleted
        deleted_todo = service.get_todo_by_id(todo_id)
        assert deleted_todo is None

    def test_multiple_todos_management(self):
        """Test managing multiple todos."""
        service = TodoService()
        interface = ConsoleInterface(service)

        # Add multiple todos
        with patch('builtins.input', side_effect=['First todo']):
            interface.handle_add_todo()

        with patch('builtins.input', side_effect=['Second todo']):
            interface.handle_add_todo()

        # Verify both todos exist
        todos = service.get_all_todos()
        assert len(todos) == 2

        # View all todos
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            interface.handle_view_todos()
            output = mock_stdout.getvalue()

        # Verify both todos appear in the output
        assert "First todo" in output
        assert "Second todo" in output

        # Get the IDs of the added todos
        todos = service.get_all_todos()
        first_id = todos[0].id
        second_id = todos[1].id

        # Mark the first one as complete
        with patch('builtins.input', side_effect=[str(first_id), 'y']):
            interface.handle_mark_todo()

        # Verify only the first one is marked complete
        first_todo = service.get_todo_by_id(first_id)
        second_todo = service.get_todo_by_id(second_id)
        assert first_todo.completed is True
        assert second_todo.completed is False

    def test_invalid_inputs_handled_gracefully(self):
        """Test that invalid inputs are handled gracefully."""
        service = TodoService()
        interface = ConsoleInterface(service)

        # Add some todos to test with
        service.add_todo("First todo")
        service.add_todo("Second todo")

        # Test invalid ID for update
        with patch('builtins.input', side_effect=['invalid_id']):
            interface.handle_update_todo()

        # Test invalid ID for delete
        with patch('builtins.input', side_effect=['invalid_id']):
            interface.handle_delete_todo()

        # Test invalid ID for mark complete
        with patch('builtins.input', side_effect=['invalid_id']):
            interface.handle_mark_todo()

        # All of these should handle the invalid input gracefully without crashing
        # The existing todos should still be there
        assert len(service.get_all_todos()) == 2  # Still has the two todos added above

    def test_empty_list_handling(self):
        """Test that viewing an empty list is handled gracefully."""
        service = TodoService()
        interface = ConsoleInterface(service)

        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            interface.handle_view_todos()
            output = mock_stdout.getvalue()

        # Should indicate that no todos were found
        assert "No todos found" in output

    def test_nonexistent_todo_operations(self):
        """Test operations on non-existent todos are handled gracefully."""
        service = TodoService()
        interface = ConsoleInterface(service)

        # Try to update a non-existent todo
        with patch('builtins.input', side_effect=['999', 'Updated title']):
            interface.handle_update_todo()

        # Try to delete a non-existent todo
        with patch('builtins.input', side_effect=['999', 'y']):
            interface.handle_delete_todo()

        # Try to mark a non-existent todo
        with patch('builtins.input', side_effect=['999', 'y']):
            interface.handle_mark_todo()

        # All of these should handle the non-existent todo gracefully
        assert len(service.get_all_todos()) == 0