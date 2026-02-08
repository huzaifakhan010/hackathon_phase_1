# Data Model: Task Organization Features

## Task Entity

### Properties
- **id**: Unique identifier for the task (string or integer)
- **title**: Title of the task (string, required)
- **description**: Detailed description of the task (string, optional)
- **completed**: Boolean indicating completion status (boolean, default: false)
- **priority**: Priority level of the task (string: "high", "medium", or "low", default: "medium")
- **tags**: List of tags associated with the task (list of strings, optional)
- **created_at**: Timestamp when the task was created (datetime)
- **updated_at**: Timestamp when the task was last updated (datetime)

### Validation Rules
- **Title**: Required, minimum 1 character
- **Priority**: Must be one of "high", "medium", or "low"
- **Tags**: Each tag must be alphanumeric with hyphens/underscores allowed, maximum 50 characters per tag
- **Completed**: Must be boolean value

### State Transitions
- **Created**: When a new task is added to the system
- **Updated**: When any property of the task is modified
- **Completed**: When the task status changes from incomplete to complete
- **Uncompleted**: When the task status changes from complete to incomplete

## TaskList Collection

### Properties
- **tasks**: List of Task entities (list of Task objects)

### Methods
- **add_task(task)**: Adds a new task to the collection
- **remove_task(task_id)**: Removes a task by ID
- **find_task(task_id)**: Finds a task by ID
- **search_tasks(keyword)**: Returns tasks containing the keyword in title or description
- **filter_tasks(priority=None, tags=None, completed=None)**: Returns tasks matching filter criteria
- **sort_tasks(sort_by="priority", ascending=False)**: Returns tasks sorted by specified attribute

## Priority Enum

### Values
- **HIGH**: "high"
- **MEDIUM**: "medium"
- **LOW**: "low"

## Tag Entity

### Properties
- **name**: The tag name (string, required)
- **created_at**: Timestamp when the tag was created (datetime)

### Validation Rules
- **Name**: Alphanumeric with hyphens/underscores allowed, maximum 50 characters
- **Name**: Must be unique within a task (no duplicate tags per task)