# Data Model: Console Todo Application

## Todo Entity

### Fields
- **id**: Integer or UUID - Unique identifier for the todo item within the session
  - Auto-generated when todo is created
  - Immutable after creation
  - Used for identification in operations like update, delete, mark complete

- **title**: String - The text description of the todo
  - Required field
  - Maximum length: 500 characters (configurable)
  - Cannot be empty or whitespace-only

- **completed**: Boolean - The completion status of the todo
  - Default: False
  - True when the todo is marked complete
  - False when the todo is incomplete

- **created_at**: DateTime - Timestamp of when the todo was created
  - Auto-generated when todo is created
  - Immutable after creation
  - Used for sorting and tracking

### Relationships
- No relationships needed as this is a simple todo entity with no dependencies

### Validation Rules
1. Title must not be empty or consist only of whitespace
2. Title must not exceed maximum character limit (500 chars)
3. ID must be unique within the current session
4. Completed status must be boolean (true/false)

### State Transitions
- **Incomplete → Complete**: When user marks todo as complete
- **Complete → Incomplete**: When user marks todo as incomplete (if this feature is needed)
- **Created**: When new todo is added with completed=False by default
- **Deleted**: When user deletes the todo (removed from memory)

## Todo Collection (In-Memory Store)

### Structure
- List or dictionary of Todo entities stored in memory
- Maintains order of creation unless explicitly sorted differently
- Cleared when application terminates

### Operations Supported
1. **Add**: Insert new Todo entity
2. **Retrieve All**: Get all Todo entities
3. **Retrieve by ID**: Get specific Todo by unique identifier
4. **Update**: Modify Todo properties (title, completed status)
5. **Delete**: Remove Todo entity by ID
6. **Filter**: Get subset of Todos based on completion status