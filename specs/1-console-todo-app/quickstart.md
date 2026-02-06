# Quickstart Guide: Console Todo Application

## Prerequisites

- Python 3.13 or higher
- UV package manager
- Console/terminal access

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Dependencies with UV
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### 3. Run the Application
```bash
python src/cli/interface.py
```

## Usage Guide

### Starting the Application
1. Navigate to the project directory
2. Activate your virtual environment
3. Run the main CLI module: `python src/cli/interface.py`

### Available Commands
Once the application starts, you'll see a menu with the following options:

1. **Add Todo**
   - Select option 1
   - Enter your todo description when prompted
   - The todo will be added to your list

2. **View Todos**
   - Select option 2
   - All todos will be displayed with their completion status
   - Completed todos will be marked with [x]
   - Incomplete todos will be marked with [ ]

3. **Update Todo**
   - Select option 3
   - Enter the ID of the todo you wish to update
   - Enter the new description for the todo
   - The todo will be updated in your list

4. **Delete Todo**
   - Select option 4
   - Enter the ID of the todo you wish to delete
   - Confirm the deletion when prompted
   - The todo will be removed from your list

5. **Mark Todo as Complete/Incomplete**
   - Select option 5
   - Enter the ID of the todo you wish to mark
   - The completion status will toggle
   - The todo status will be updated

6. **Exit**
   - Select option 6 to quit the application
   - Note: All todos will be lost when the application exits

### Example Workflow
```
Welcome to the Todo Application!
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo Complete/Incomplete
6. Exit

Choose an option: 1
Enter todo description: Buy groceries
Todo added successfully!

Choose an option: 2
Todos:
1. [ ] Buy groceries

Choose an option: 5
Enter todo ID to mark: 1
Todo status updated!

Choose an option: 2
Todos:
1. [x] Buy groceries

Choose an option: 6
Goodbye!
```

## Troubleshooting

### Common Issues
- **Python version mismatch**: Ensure you're using Python 3.13 or higher
- **Module not found**: Make sure you've activated the virtual environment and installed dependencies
- **Permission errors**: Check that you have proper file permissions

### Application State
- Remember that all data is stored in memory only
- Closing the application will erase all todos
- For persistent storage, future phases will implement database integration