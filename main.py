#!/usr/bin/env python3
"""
Main entry point for the Console Todo Application.
This file serves as an alternative entry point to avoid import issues.
"""

from src.services.todo_service import TodoService
from src.cli.interface import ConsoleInterface


def main():
    """Entry point for the application."""
    # Create the service and interface
    todo_service = TodoService()
    interface = ConsoleInterface(todo_service)

    # Run the application
    interface.run()


if __name__ == "__main__":
    main()