# Data Model: Execution Plan for Evolution of Todo

## Core Entities

### Task
- **Fields**:
  - id: String (unique identifier)
  - title: String (task description)
  - description: String (optional detailed description)
  - status: Enum (pending, in-progress, completed)
  - priority: Enum (low, medium, high, urgent)
  - tags: Array<String> (categories/labels)
  - due_date: DateTime (optional deadline)
  - created_at: DateTime (timestamp)
  - updated_at: DateTime (timestamp)
  - completed_at: DateTime (optional timestamp)
  - recurrence_pattern: String (optional recurrence rule for recurring tasks)

- **Validation Rules**:
  - title is required and must be 1-200 characters
  - status must be one of the allowed enum values
  - priority must be one of the allowed enum values
  - due_date must be in the future if provided
  - created_at and updated_at are automatically set by the system

- **State Transitions**:
  - pending → in-progress → completed
  - completed → pending (for recurring tasks)

### User
- **Fields**:
  - id: String (unique identifier)
  - email: String (unique, valid email format)
  - name: String (display name)
  - created_at: DateTime (timestamp)
  - preferences: Object (user settings)

- **Validation Rules**:
  - email is required and must be unique and valid format
  - name is required and must be 1-100 characters

### RecurrenceRule
- **Fields**:
  - id: String (unique identifier)
  - pattern: Enum (daily, weekly, monthly, yearly)
  - interval: Integer (frequency multiplier, e.g., every 2 weeks)
  - start_date: DateTime (when recurrence begins)
  - end_date: DateTime (optional end date)
  - days_of_week: Array<Integer> (for weekly patterns)
  - days_of_month: Array<Integer> (for monthly patterns)

- **Validation Rules**:
  - pattern must be one of the allowed enum values
  - interval must be positive integer
  - start_date must be before end_date if provided

## Relationships
- User owns many Tasks
- Task optionally has one RecurrenceRule (for recurring tasks)
- Task has many Tags (many-to-many relationship)

## Business Rules
- A user can only access their own tasks
- Completed tasks can be archived after 30 days
- Recurring tasks generate new tasks based on their recurrence pattern
- Tasks with due dates trigger notifications at specified times