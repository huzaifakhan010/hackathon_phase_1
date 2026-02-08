# Contribution Guidelines

Thank you for your interest in contributing to the Evolution of Todo project! This document outlines the guidelines for contributing to the project.

## Table of Contents
1. [Getting Started](#getting-started)
2. [Development Workflow](#development-workflow)
3. [Coding Standards](#coding-standards)
4. [Testing](#testing)
5. [Documentation](#documentation)
6. [Submitting Changes](#submitting-changes)
7. [Community Guidelines](#community-guidelines)

## Getting Started

### Prerequisites
- Python 3.13+
- UV package manager
- Git
- Basic understanding of the project architecture

### Setup
1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/evolution-of-todo.git`
3. Navigate to the project directory: `cd evolution-of-todo`
4. Install dependencies: `uv sync`
5. Create a new branch for your feature: `git checkout -b feature/your-feature-name`

## Development Workflow

### Spec-Driven Development
This project follows a strict Spec-Driven Development (SDD) methodology:
1. Create or update specifications in the `specs/` directory before implementing code
2. Ensure specifications are comprehensive and unambiguous
3. Use the specifications to guide code generation
4. Refine specifications iteratively based on implementation feedback

### Branch Naming Convention
- Feature branches: `feature/descriptive-name`
- Bug fix branches: `fix/descriptive-name`
- Hotfix branches: `hotfix/descriptive-name`

### Commit Messages
- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters or less
- Reference issues and pull requests after a blank line

Example:
```
Add user authentication to CLI

This commit introduces user authentication functionality to the CLI
interface, allowing users to register and login.

Fixes #123
```

## Coding Standards

### Python
- Follow PEP 8 style guide
- Use type hints for all function parameters and return values
- Write docstrings for all public classes, functions, and modules
- Keep functions small and focused on a single responsibility
- Use meaningful variable and function names

### File Structure
- Place all source code in the `src/` directory
- Organize code into logical packages (models, services, cli, utils)
- Include `__init__.py` files in all packages
- Follow the established project structure

### Naming Conventions
- Use snake_case for variables, functions, and files
- Use PascalCase for class names
- Use UPPER_CASE for constants

## Testing

### Test Structure
- Unit tests in `tests/unit/`
- Integration tests in `tests/integration/`
- End-to-end tests in `tests/e2e/`

### Test Requirements
- All new features must include appropriate tests
- Bug fixes must include regression tests
- Maintain or improve code coverage
- Tests should be isolated and deterministic

### Running Tests
- Run all tests: `pytest`
- Run specific test file: `pytest tests/unit/test_example.py`
- Run with coverage: `pytest --cov=src`

## Documentation

### Code Documentation
- Include docstrings for all public functions, classes, and modules
- Document complex algorithms and business logic
- Update documentation when making changes

### Project Documentation
- Update README.md if adding new features
- Add new documentation to the `docs/` directory
- Keep documentation synchronized with code changes

## Submitting Changes

### Pull Request Process
1. Ensure all tests pass
2. Update documentation as needed
3. Squash commits if necessary to create a clean history
4. Submit a pull request to the `master` branch
5. Include a detailed description of the changes
6. Reference related issues

### Code Review
- All submissions require review before merging
- Address feedback promptly
- Be respectful and constructive in reviews

## Community Guidelines

### Be Respectful
- Treat everyone with respect and kindness
- Be welcoming to newcomers
- Be patient with questions

### Be Constructive
- Provide helpful feedback
- Focus on improving the codebase
- Offer solutions, not just criticism

### Reporting Issues
- Use the issue tracker for bug reports and feature requests
- Provide detailed reproduction steps for bugs
- Check existing issues before creating new ones

## Questions?
If you have questions about contributing, feel free to open an issue or contact the maintainers.

Thank you for contributing to the Evolution of Todo project!