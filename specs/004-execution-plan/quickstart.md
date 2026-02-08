# Quickstart Guide: Evolution of Todo Project

## Prerequisites

- Python 3.13+
- UV package manager
- Git
- Node.js (for Phase II+)
- Docker (for Phase IV+)
- WSL 2 (for Windows users)

## Setup

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd evolution-of-todo
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application

### Phase I (Python CLI)
```bash
uv run -m src.main
```

### Phase II+ (Web Application)
```bash
# Backend
cd backend
uv run -m src.main

# Frontend
cd frontend
npm run dev
```

## Development Workflow

1. Create a new feature branch:
   ```bash
   git checkout -b <feature-branch-name>
   ```

2. Create specifications before implementation:
   ```bash
   # Follow the SDD workflow: spec → code generation → testing
   ```

3. Use Qwen for all code generation:
   ```
   Generate code strictly from this spec: [paste spec content]
   ```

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

## Python Packaging Rules

- Always include `__init__.py` files in `src/` and all subpackages
- Execute only with `uv run -m src.main` from project root
- No `sys.path.append` hacks or other path manipulation
- Use proper Python package imports following PEP 8 standards

## Qwen Prompting

When requesting code generation from Qwen, always follow this format:
```
Generate code strictly from this spec: [paste spec content]
```

## Troubleshooting

- If you encounter import errors, verify that all `__init__.py` files are present
- If the application won't run, ensure you're executing from the project root with `uv run -m src.main`
- For environment issues, recreate the virtual environment with `uv sync --refresh`