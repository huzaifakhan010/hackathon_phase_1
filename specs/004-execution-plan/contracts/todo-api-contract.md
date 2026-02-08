# Todo API Contract

## Overview
RESTful API for managing todo tasks with user authentication and advanced features like recurring tasks and due date reminders.

## Base URL
`https://api.evolutionoftodo.com/v1`

## Authentication
All endpoints require JWT authentication in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Headers
- `Content-Type: application/json`
- `Accept: application/json`

## Endpoints

### User Management

#### POST /users/register
Register a new user
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "secure_password",
    "name": "John Doe"
  }
  ```
- **Response**: 201 Created
  ```json
  {
    "id": "user_123",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2023-01-01T00:00:00Z"
  }
  ```

#### POST /users/login
Authenticate user and return JWT
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "secure_password"
  }
  ```
- **Response**: 200 OK
  ```json
  {
    "access_token": "jwt_token",
    "refresh_token": "refresh_token",
    "expires_in": 3600
  }
  ```

### Task Management

#### GET /users/{user_id}/tasks
Retrieve all tasks for a user
- **Path Parameters**: `user_id` (string)
- **Query Parameters**:
  - `status` (optional): pending, in-progress, completed
  - `priority` (optional): low, medium, high, urgent
  - `tag` (optional): filter by tag
  - `due_before` (optional): ISO date string
  - `limit` (optional): number of results (default: 20)
  - `offset` (optional): offset for pagination (default: 0)
- **Response**: 200 OK
  ```json
  {
    "tasks": [
      {
        "id": "task_123",
        "title": "Complete project",
        "description": "Finish the todo app project",
        "status": "pending",
        "priority": "high",
        "tags": ["work", "important"],
        "due_date": "2023-12-31T23:59:59Z",
        "created_at": "2023-01-01T00:00:00Z",
        "updated_at": "2023-01-01T00:00:00Z",
        "completed_at": null,
        "recurrence_pattern": null
      }
    ],
    "pagination": {
      "total": 1,
      "limit": 20,
      "offset": 0
    }
  }
  ```

#### POST /users/{user_id}/tasks
Create a new task
- **Path Parameters**: `user_id` (string)
- **Request Body**:
  ```json
  {
    "title": "New task",
    "description": "Task description",
    "priority": "medium",
    "tags": ["personal"],
    "due_date": "2023-12-31T23:59:59Z",
    "recurrence_pattern": null
  }
  ```
- **Response**: 201 Created
  ```json
  {
    "id": "task_456",
    "title": "New task",
    "description": "Task description",
    "status": "pending",
    "priority": "medium",
    "tags": ["personal"],
    "due_date": "2023-12-31T23:59:59Z",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z",
    "completed_at": null,
    "recurrence_pattern": null
  }
  ```

#### GET /users/{user_id}/tasks/{task_id}
Retrieve a specific task
- **Path Parameters**: `user_id` (string), `task_id` (string)
- **Response**: 200 OK
  ```json
  {
    "id": "task_123",
    "title": "Complete project",
    "description": "Finish the todo app project",
    "status": "pending",
    "priority": "high",
    "tags": ["work", "important"],
    "due_date": "2023-12-31T23:59:59Z",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z",
    "completed_at": null,
    "recurrence_pattern": null
  }
  ```

#### PUT /users/{user_id}/tasks/{task_id}
Update a task
- **Path Parameters**: `user_id` (string), `task_id` (string)
- **Request Body**:
  ```json
  {
    "title": "Updated task title",
    "status": "in-progress",
    "priority": "high",
    "tags": ["work", "urgent"],
    "due_date": "2023-12-31T23:59:59Z"
  }
  ```
- **Response**: 200 OK
  ```json
  {
    "id": "task_123",
    "title": "Updated task title",
    "description": "Finish the todo app project",
    "status": "in-progress",
    "priority": "high",
    "tags": ["work", "urgent"],
    "due_date": "2023-12-31T23:59:59Z",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-02T00:00:00Z",
    "completed_at": null,
    "recurrence_pattern": null
  }
  ```

#### DELETE /users/{user_id}/tasks/{task_id}
Delete a task
- **Path Parameters**: `user_id` (string), `task_id` (string)
- **Response**: 204 No Content

#### PATCH /users/{user_id}/tasks/{task_id}/status
Update task status
- **Path Parameters**: `user_id` (string), `task_id` (string)
- **Request Body**:
  ```json
  {
    "status": "completed"
  }
  ```
- **Response**: 200 OK
  ```json
  {
    "id": "task_123",
    "status": "completed",
    "completed_at": "2023-01-02T10:00:00Z",
    "updated_at": "2023-01-02T10:00:00Z"
  }
  ```

### Advanced Features

#### POST /users/{user_id}/tasks/{task_id}/schedule-reminder
Schedule a reminder for a task
- **Path Parameters**: `user_id` (string), `task_id` (string)
- **Request Body**:
  ```json
  {
    "reminder_time": "2023-12-30T09:00:00Z",
    "notification_method": "email" // or "push", "sms"
  }
  ```
- **Response**: 201 Created
  ```json
  {
    "id": "reminder_789",
    "task_id": "task_123",
    "reminder_time": "2023-12-30T09:00:00Z",
    "notification_method": "email",
    "created_at": "2023-01-01T00:00:00Z"
  }
  ```

## Error Responses
All error responses follow this format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {} // Optional additional details
  }
}
```

## Rate Limiting
- Authenticated requests: 1000 requests/hour per user
- Unauthenticated requests: 100 requests/hour per IP