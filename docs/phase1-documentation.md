# Phase I Documentation: Python CLI Todo Application

## Overview
Phase I of the Evolution of Todo project implements a command-line interface (CLI) todo application using Python 3.13+. This phase focuses on basic task management functionality with in-memory storage.

## Features Implemented
- **Task Management**: Add, delete, update, view, and mark tasks as complete
- **Task Properties**: Title, description, status (pending/in-progress/completed), priority (low/medium/high/urgent), tags, due dates
- **Search & Filter**: Search tasks by title/description, filter by status/priority/tag
- **Sorting**: Sort tasks by due date, priority, or creation date
- **Recurring Tasks**: Support for recurring tasks with pattern-based scheduling
- **Due Date Reminders**: Support for setting due dates and reminders

## Architecture
The application follows a simple layered architecture:
- **CLI Layer**: Command-line interface for user interaction
- **Service Layer**: Business logic and task management operations
- **Model Layer**: Data models and validation
- **Utility Layer**: Helper functions and constants

## Getting Started

### Prerequisites
- Python 3.13+
- UV package manager

### Installation
1. Clone the repository
2. Install dependencies: `uv sync`
3. Activate the virtual environment: `source .venv/bin/activate` (Linux/Mac) or `.venv\Scripts\activate` (Windows)

### Running the Application
Execute: `uv run -m src.main`

## CLI Commands
- `add <title> [description] [priority]` - Add a new task
- `list [status|priority]` - List all tasks or filter by status/priority
- `complete <task_id>` - Mark a task as completed
- `delete <task_id>` - Delete a task
- `update <task_id> <field> <value>` - Update a task property
- `search <query>` - Search tasks by title or description
- `sort <by> [ascending|descending]` - Sort tasks by due date, priority, or creation date
- `quit` or `exit` - Exit the application

## Data Models
### Task
- `id`: Unique identifier
- `title`: Task title (required, 1-200 characters)
- `description`: Optional task description
- `status`: Task status (pending, in-progress, completed)
- `priority`: Task priority (low, medium, high, urgent)
- `tags`: List of tags/categories
- `due_date`: Optional due date
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp
- `completed_at`: Completion timestamp (if completed)
- `recurrence_pattern`: Recurrence pattern for recurring tasks

### User
- `id`: Unique identifier
- `email`: User's email address
- `name`: User's display name
- `created_at`: Creation timestamp
- `preferences`: User preferences dictionary

### RecurrenceRule
- `id`: Unique identifier
- `pattern`: Recurrence pattern (daily, weekly, monthly, yearly)
- `interval`: Frequency multiplier
- `start_date`: When recurrence begins
- `end_date`: Optional end date
- `days_of_week`: Days of week for weekly patterns
- `days_of_month`: Days of month for monthly patterns

## Testing
The application includes comprehensive unit and integration tests:
- Model validation tests
- Service layer functionality tests
- CLI interface tests

Run tests with: `pytest`

## Configuration
The application uses a configuration module with environment-based settings for:
- Database URLs
- API settings
- Feature flags
- Internationalization options

## Error Handling
The application implements proper error handling with:
- Input validation
- Exception handling
- User-friendly error messages

## Future Enhancements
Phase I lays the foundation for future phases:
- Phase II: Full-stack web application with Next.js and FastAPI
- Phase III: AI-powered features with OpenAI integration
- Phase IV: Kubernetes deployment with Minikube and Helm
- Phase V: Cloud deployment with Kafka and Dapr

## Known Limitations
- In-memory storage (data is lost when application exits)
- No persistent storage or database integration
- CLI-only interface (no GUI)