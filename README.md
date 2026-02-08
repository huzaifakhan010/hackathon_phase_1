# Evolution of Todo

## Overview
This project implements a comprehensive todo application that evolves through 5 distinct phases, starting from a simple Python CLI application and progressing to a cloud-native solution with AI capabilities.

## Project Structure
```
evolution-of-todo/
├── .spec-kit/           # Spec-Kit configuration
├── .specify/            # Spec-Kit Plus tools
├── specs/               # All specifications
│   ├── overview.md
│   ├── architecture.md
│   ├── features/
│   ├── api/
│   ├── database/
│   └── ui/
├── src/                 # Source code
│   ├── __init__.py      # Mandatory for Python packaging
│   ├── main.py
│   ├── models/
│   ├── services/
│   └── cli/
├── tests/               # Test suite
├── docs/                # Documentation
└── QWEN.md              # Qwen prompting guidelines
```

## Phases
1. **Phase I**: Python CLI application with in-memory storage
2. **Phase II**: Full-stack web application with Next.js and FastAPI
3. **Phase III**: AI-powered todo chatbot with OpenAI integration
4. **Phase IV**: Local Kubernetes deployment with Minikube and Helm
5. **Phase V**: Cloud deployment with DigitalOcean Kubernetes, Kafka, and Dapr

## Setup
1. Ensure Python 3.13+ is installed
2. Install UV package manager
3. Run `uv sync` to install dependencies
4. Activate the virtual environment with `source .venv/bin/activate` (Linux/Mac) or `.venv\Scripts\activate` (Windows)
5. Run the application with `uv run -m src.main`

## Usage
The application features a numbered menu-style CLI interface with descriptions:
```
=======================================================
                 TODO APPLICATION MENU                 
=======================================================
1. Add Task – Create new todo items with title, description, priority, tags
2. View All Tasks – Display all tasks with status, priority, tags
3. Update Task – Modify existing task details
4. Mark Task Complete – Toggle task completion status
5. Delete Task – Remove tasks from the list
6. Search Tasks – Search by keyword in title or description
7. Filter Tasks – Filter by status, priority, or tags
8. Sort Tasks – Sort by priority, title, or status
9. Add Recurring Task – Create repeating tasks (e.g. weekly meeting)
10. Set Due Date & Reminder – Add deadline and reminder to task
11. Exit
=======================================================
```

The application now uses auto-incrementing integer IDs (1, 2, 3...) for tasks instead of UUIDs, making them easier to reference in the CLI.

## Development Workflow
1. Create a new feature branch
2. Create specifications before implementation
3. Use Qwen for all code generation with the format: "Generate code strictly from this spec: [paste spec content]""# todo_app_cli_with_aicli" 
