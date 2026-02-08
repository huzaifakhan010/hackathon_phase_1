# Quickstart Guide: Basic Task CRUD Operations

## Setup

1. Ensure you have Python 3.13+ installed on your system
2. Clone the repository
3. Navigate to the project root directory

## Running the Application

To run the CLI Todo application:

```bash
python src/main.py
```

## Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Enter a title and optional description to create a new task
2. **View Tasks**: Display all tasks with their ID, title, description, and completion status
3. **Update Task**: Modify the title or description of an existing task by specifying its ID
4. **Mark Complete**: Change the status of a task to completed by specifying its ID
5. **Mark Incomplete**: Change the status of a task to incomplete by specifying its ID
6. **Delete Task**: Remove a task from the list by specifying its ID
7. **Exit**: Quit the application

### Example Workflow

1. Select "Add Task" and enter:
   - Title: "Buy groceries"
   - Description: "Milk, bread, eggs"
   - The system assigns ID 1 to this task

2. Select "View Tasks" to see all tasks in the list

3. Select "Mark Complete" and enter ID 1 to mark the task as completed

4. Select "Update Task" to modify the title or description of a task

5. Select "Delete Task" to remove a task from the list

## Error Handling

- If you enter an invalid task ID, the system will display an error message
- If you try to perform an operation on a non-existent task, the system will notify you
- Empty titles will be rejected when adding or updating tasks

## Exiting the Application

Select option 7 or "Exit" from the main menu to quit the application. Note that all tasks are stored in memory only and will be lost when the application exits.