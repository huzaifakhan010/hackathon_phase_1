# Data Model: Basic Task CRUD Operations

## Task Entity

**Description**: Represents a single todo item in the system

**Fields**:
- `id` (integer): Unique identifier for the task, auto-generated when added to the TodoList
- `title` (string): Required title of the task, cannot be empty
- `description` (string): Optional detailed description of the task, can be empty
- `completed` (boolean): Status indicating whether the task is completed or not, defaults to False

**Validation Rules**:
- `id` must be unique within the TodoList
- `title` must be a non-empty string (1+ characters)
- `description` can be any string including empty
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` → `completed`: When user marks task as complete
- `completed` → `incomplete`: When user marks task as incomplete

## TodoList Entity

**Description**: Collection of Task entities with operations to manage them

**Fields**:
- `tasks` (list of Task objects): Internal storage of Task objects, maintained in order of addition

**Operations**:
- `add_task(title, description)`: Creates a new Task with auto-generated ID and adds to the list
- `get_all_tasks()`: Returns all tasks in the list
- `get_task_by_id(task_id)`: Returns the task with the specified ID or None if not found
- `update_task(task_id, new_title=None, new_description=None)`: Updates the specified task's title and/or description
- `mark_complete(task_id)`: Sets the completed status of the specified task to True
- `mark_incomplete(task_id)`: Sets the completed status of the specified task to False
- `delete_task(task_id)`: Removes the specified task from the list

**Validation Rules**:
- All operations must specify a valid task_id that exists in the list
- Update operations must provide at least one field to update
- Delete operations must specify an existing task_id