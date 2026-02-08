# Phase I Demo Script

This script outlines the demonstration of the Evolution of Todo Phase I application.

## Introduction (30 seconds)
- Welcome to the Evolution of Todo Phase I demo
- Phase I is a Python CLI application with in-memory storage
- Implements basic task management functionality
- Foundation for future phases (web app, AI features, cloud deployment)

## Demo Steps

### 1. Application Launch (10 seconds)
- Show the command prompt
- Run the application: `python -m src.main`
- Briefly explain the CLI interface

### 2. Adding Tasks (20 seconds)
- Add a simple task: `add "Buy groceries" "Milk, eggs, bread" high`
- Add another task: `add "Finish report" "Complete quarterly report" medium`
- Show that tasks are added successfully

### 3. Listing Tasks (15 seconds)
- List all tasks: `list`
- Show different tasks with their properties (title, status, priority)
- Demonstrate filtering by priority: `list high`

### 4. Updating Tasks (20 seconds)
- Update a task: `update <task_id> priority low`
- Update a task: `update <task_id> title "Updated task title"`
- Show that the task was updated

### 5. Task Completion (15 seconds)
- Mark a task as completed: `complete <task_id>`
- Verify the task status changed: `list completed`

### 6. Searching and Sorting (25 seconds)
- Search for tasks: `search report`
- Sort tasks by priority: `sort priority`
- Sort tasks by due date: `sort due_date`

### 7. Deleting Tasks (10 seconds)
- Delete a task: `delete <task_id>`
- Verify the task is gone: `list`

### 8. Exit Application (5 seconds)
- Exit the application: `quit`

## Key Points to Highlight
- Clean, intuitive CLI interface
- Comprehensive task management features
- Proper validation and error handling
- Well-structured code following SDD methodology
- Foundation for future phases

## Expected Duration
- Total demo time: ~2.5 minutes
- Allow extra time for questions

## Backup Plan
- If live demo fails, show pre-recorded video
- Have screenshots ready as alternative
- Prepare answers for common questions about architecture and implementation

## Notes for Presenter
- Speak clearly and at a moderate pace
- Explain what you're doing before typing commands
- Point out interesting features as you demonstrate them
- Be prepared to answer technical questions about the implementation
- Emphasize how this phase sets up for future evolution