"""
Console interface for the todo application.
"""

from typing import Optional
from src.services.todo_service import TodoService
from src.lib.validators import validate_todo_title, validate_todo_id, validate_completion_status


class ConsoleInterface:
    """
    Console interface that handles user interaction and delegates to the TodoService.
    """

    def __init__(self, todo_service: TodoService):
        """
        Initializes the console interface with a todo service.

        Args:
            todo_service: The service to handle todo operations
        """
        self.todo_service = todo_service

    def display_menu(self):
        """Displays the main menu options to the user."""
        print("\n" + "="*40)
        print("         TODO APPLICATION")
        print("="*40)
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Todo Complete/Incomplete")
        print("6. Exit")
        print("="*40)

    def handle_add_todo(self):
        """Handles the add todo workflow."""
        print("\n--- Add New Todo ---")
        title = input("Enter todo description: ").strip()

        is_valid, error_msg = validate_todo_title(title)
        if not is_valid:
            print(f"Error: {error_msg}")
            return

        try:
            todo = self.todo_service.add_todo(title)
            print(f"✓ Todo added successfully with ID: {todo.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_todos(self):
        """Handles displaying all todos to the user."""
        print("\n--- All Todos ---")
        todos = self.todo_service.get_all_todos()

        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            status = "[x]" if todo.completed else "[ ]"
            print(f"{todo.id}. {status} {todo.title}")

    def handle_update_todo(self):
        """Handles the update todo workflow."""
        print("\n--- Update Todo ---")

        # Get todo ID
        id_input = input("Enter the ID of the todo to update: ").strip()
        is_valid, error_msg, todo_id = validate_todo_id(id_input)

        if not is_valid:
            print(f"Error: {error_msg}")
            return

        # Check if todo exists
        existing_todo = self.todo_service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        # Get new title
        new_title = input(f"Enter new title (current: '{existing_todo.title}'): ").strip()

        # Only validate and update title if provided
        if new_title:
            is_valid, error_msg = validate_todo_title(new_title)
            if not is_valid:
                print(f"Error: {error_msg}")
                return

        # Update todo
        if new_title:
            success = self.todo_service.update_todo(todo_id, title=new_title)
        else:
            success = self.todo_service.update_todo(todo_id)  # Just update without changing title

        if success:
            print(f"✓ Todo with ID {todo_id} updated successfully.")
        else:
            print(f"Error: Failed to update todo with ID {todo_id}.")

    def handle_delete_todo(self):
        """Handles the delete todo workflow."""
        print("\n--- Delete Todo ---")

        # Get todo ID
        id_input = input("Enter the ID of the todo to delete: ").strip()
        is_valid, error_msg, todo_id = validate_todo_id(id_input)

        if not is_valid:
            print(f"Error: {error_msg}")
            return

        # Confirm deletion
        existing_todo = self.todo_service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete '{existing_todo.title}'? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("Deletion cancelled.")
            return

        # Delete todo
        success = self.todo_service.delete_todo(todo_id)
        if success:
            print(f"✓ Todo with ID {todo_id} deleted successfully.")
        else:
            print(f"Error: Failed to delete todo with ID {todo_id}.")

    def handle_mark_todo(self):
        """Handles the mark todo as complete/incomplete workflow."""
        print("\n--- Mark Todo Complete/Incomplete ---")

        # Get todo ID
        id_input = input("Enter the ID of the todo to mark: ").strip()
        is_valid, error_msg, todo_id = validate_todo_id(id_input)

        if not is_valid:
            print(f"Error: {error_msg}")
            return

        # Check if todo exists
        existing_todo = self.todo_service.get_todo_by_id(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found.")
            return

        # Ask for status
        status_input = input(f"Mark as complete? Current: {'Complete' if existing_todo.completed else 'Incomplete'} (y/N): ").strip().lower()

        if status_input in ['y', 'yes']:
            success = self.todo_service.mark_complete(todo_id)
            if success:
                print(f"✓ Todo with ID {todo_id} marked as complete.")
            else:
                print(f"Error: Failed to mark todo with ID {todo_id} as complete.")
        else:
            success = self.todo_service.mark_incomplete(todo_id)
            if success:
                print(f"✓ Todo with ID {todo_id} marked as incomplete.")
            else:
                print(f"Error: Failed to mark todo with ID {todo_id} as incomplete.")

    def run(self):
        """
        Starts the main application loop.
        Displays menu and handles user input continuously
        until the user chooses to exit.
        """
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()

            try:
                choice = input("\nEnter your choice (1-6): ").strip()

                if choice == '1':
                    self.handle_add_todo()
                elif choice == '2':
                    self.handle_view_todos()
                elif choice == '3':
                    self.handle_update_todo()
                elif choice == '4':
                    self.handle_delete_todo()
                elif choice == '5':
                    self.handle_mark_todo()
                elif choice == '6':
                    print("\nGoodbye!")
                    break
                else:
                    print(f"\nInvalid choice: {choice}. Please enter a number between 1-6.")

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nAn unexpected error occurred: {e}")
                print("Please try again.")


def main():
    """Entry point for the application."""
    # Create the service and interface
    todo_service = TodoService()
    interface = ConsoleInterface(todo_service)

    # Run the application
    interface.run()


if __name__ == "__main__":
    main()