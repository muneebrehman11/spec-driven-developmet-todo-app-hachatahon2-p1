# Console Todo Application

A command-line todo application that runs entirely in memory without any file or database persistence. The application provides basic todo management functionality through a console interface.

## Features

- Add new todos
- View all todos with their completion status
- Update existing todos
- Delete todos
- Mark todos as complete/incomplete
- In-memory storage (todos are cleared when application exits)

## Prerequisites

- Python 3.13 or higher
- pip package manager

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd console-todo-app
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

To run the application:
```bash
python src/cli/interface.py
```

The application will present a menu with the following options:
1. Add Todo - Add a new todo item
2. View Todos - Show all todos with their status
3. Update Todo - Modify an existing todo
4. Delete Todo - Remove a todo from the list
5. Mark Todo Complete/Incomplete - Toggle the completion status
6. Exit - Quit the application

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo domain model
├── services/
│   └── todo_service.py  # Business logic for todo operations
├── cli/
│   └── interface.py     # Console interface and menu system
└── lib/
    └── validators.py    # Input validation utilities

tests/
├── unit/
│   ├── test_todo.py     # Todo model tests
│   └── test_todo_service.py  # Service layer tests
├── integration/
│   └── test_cli_integration.py  # CLI integration tests
└── contract/
    └── test_api_contract.py  # API contract tests (if applicable)
```

## Development

To run tests:
```bash
pytest
```

To run tests with coverage:
```bash
pytest --cov=src
```

## License

MIT