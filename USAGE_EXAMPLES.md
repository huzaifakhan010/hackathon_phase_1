# Enhanced Todo Application Usage Examples

## Basic Usage

The Enhanced Todo application provides a command-line interface for managing your tasks with advanced features like priorities, tags, search, filter, and sort. Here are some common usage examples:

### Adding a Task with Priority and Tags
1. From the main menu, select option 1 ("Add Task")
2. Enter the task title when prompted
3. Optionally enter a description when prompted
4. Select a priority level (High, Medium, Low)
5. Optionally enter tags (comma-separated) when prompted
6. The system will assign an ID and add the task to your list

Example:
```
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, bread, eggs
Select priority level:
1. High
2. Medium (default)
3. Low
Enter choice (1-3, default 2): 2
Enter tags (comma-separated, optional, press Enter to skip): personal,shopping
Task added successfully!
ID: 1 | [MEDIUM] Buy groceries | Milk, bread, eggs | Status: Incomplete | Tags: personal, shopping
```

### Viewing Tasks
1. From the main menu, select option 2 ("View All Tasks")
2. All tasks will be displayed with their ID, priority, title, description, status, and tags

Example output:
```
Current tasks:
ID: 1 | [HIGH] Complete project proposal | Draft document for client | Status: Incomplete | Tags: work,urgent
ID: 2 | [MEDIUM] Buy groceries | Milk, bread, eggs | Status: Incomplete | Tags: personal,shopping
ID: 3 | [LOW] Learn Python | Complete online course | Status: Complete | Tags: learning
```

### Updating a Task
1. From the main menu, select option 3 ("Update Task")
2. Enter the task ID you want to update
3. Enter the new title (or press Enter to keep current)
4. Enter the new description (or press Enter to keep current)
5. Optionally select a new priority level
6. Optionally enter new tags (comma-separated)

### Marking a Task as Complete
1. From the main menu, select option 4 ("Mark Task Complete")
2. Enter the task ID you want to mark complete

### Deleting a Task
1. From the main menu, select option 5 ("Delete Task")
2. Enter the task ID you want to delete

### Searching Tasks
1. From the main menu, select option 6 ("Search Tasks")
2. Enter a keyword to search in titles and descriptions
3. The system will display all matching tasks

Example:
```
Enter keyword to search: project
Found 1 task(s) containing 'project':
ID: 1 | [HIGH] Complete project proposal | Draft document for client | Status: Incomplete | Tags: work,urgent
```

### Filtering Tasks
1. From the main menu, select option 7 ("Filter Tasks")
2. Optionally select a priority level to filter by
3. Optionally enter tags to filter by (comma-separated)
4. Optionally select a completion status to filter by
5. The system will display all tasks matching the filter criteria

Example:
```
Filter by priority? (current: none)
1. High
2. Medium
3. Low
Press Enter to skip priority filter
Enter choice (1-3, or Enter to skip): 1
Filter by tags (comma-separated, press Enter to skip): work
Filter by completion status?
1. Completed
2. Incomplete
Press Enter to skip completion filter
Enter choice (1-2, or Enter to skip): 2
Found 1 task(s) matching filter criteria:
ID: 1 | [HIGH] Complete project proposal | Draft document for client | Status: Incomplete | Tags: work,urgent
```

### Sorting Tasks
1. From the main menu, select option 8 ("Sort Tasks")
2. Select how to sort (by Priority, Title, or Completion status)
3. Select sort order (Ascending or Descending)
4. The system will display all tasks in the sorted order

Example:
```
Sort by:
1. Priority (default)
2. Title
3. Completion status
Enter choice (1-3, default 1): 2
Sort order:
1. Ascending (default)
2. Descending
Enter choice (1-2, default 1): 2
Tasks sorted by title (descending):
ID: 3 | [LOW] Learn Python | Complete online course | Status: Complete | Tags: learning
ID: 2 | [MEDIUM] Buy groceries | Milk, bread, eggs | Status: Incomplete | Tags: personal,shopping
ID: 1 | [HIGH] Complete project proposal | Draft document for client | Status: Incomplete | Tags: work,urgent
```

### Exiting the Application
1. From the main menu, select option 9 ("Exit")
2. The application will terminate

## Error Handling

The application handles various error conditions:

- **Empty task titles**: The system will reject tasks with empty titles
- **Invalid priorities**: The system will only accept 'high', 'medium', or 'low' as priorities
- **Invalid tags**: Tags must be alphanumeric with hyphens/underscores allowed, max 50 characters
- **Invalid task IDs**: When performing operations on non-existent tasks, the system will show an error
- **Cancellation**: You can type 'cancel', 'quit', or 'exit' at any input prompt to return to the previous menu

## Limitations

- All data is stored in memory only and will be lost when the application exits
- The application supports up to 1000 tasks efficiently
- Only one user can use the application at a time
- Tag names must be unique within a single task (no duplicates)