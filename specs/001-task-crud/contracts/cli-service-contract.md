# CLI Service Contract: Basic Task CRUD Operations

## Purpose
This document defines the contract for the CLI service that handles user interactions for the Todo application. It specifies the interface between the user and the underlying data model.

## CLI Commands Interface

### Main Menu Options
The application presents a numbered menu with the following options:

1. **Add Task**
   - Input: Title (required), Description (optional)
   - Output: Success message with assigned task ID, or error message
   - Error Conditions: Empty title

2. **View Tasks**
   - Input: None
   - Output: List of all tasks with ID, Title, Description, and Status
   - Output Format:
     ```
     ID: [id] | [Title] | [Description] | [Status: Complete/Incomplete]
     ```

3. **Update Task**
   - Input: Task ID, New Title (optional), New Description (optional)
   - Output: Success message or error message
   - Error Conditions: Invalid task ID, no changes provided

4. **Mark Complete**
   - Input: Task ID
   - Output: Success message or error message
   - Error Conditions: Invalid task ID

5. **Mark Incomplete**
   - Input: Task ID
   - Output: Success message or error message
   - Error Conditions: Invalid task ID

6. **Delete Task**
   - Input: Task ID
   - Output: Success message or error message
   - Error Conditions: Invalid task ID

7. **Exit**
   - Input: None
   - Output: Exit message and application termination

## Data Validation Contract

### Input Validation
- Task titles must be non-empty strings (1+ characters)
- Task IDs must be positive integers corresponding to existing tasks
- Descriptions can be empty strings

### Error Handling Contract
- All error conditions must result in user-friendly error messages
- The application must not crash on invalid inputs
- After an error, the main menu must be displayed again

## State Management Contract

### Persistence
- All tasks are stored in memory only
- Data is lost when the application terminates
- No external persistence is provided in Phase I

### Operation Atomicity
- Each operation is atomic - either it succeeds completely or fails with no changes
- Invalid operations do not alter the state of the task list

## User Experience Contract

### Response Time
- All operations must complete within 1 second under normal conditions
- Menu navigation must be instantaneous

### Error Recovery
- After an error, the application returns to the main menu
- Users can continue using the application after errors