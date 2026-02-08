# API Contract: Task Organization Features

## Overview
This document defines the API contracts for the new task organization features: priorities, tags, search, and filter/sort functionality.

## Task Object Definition
```
{
  "id": "string | integer",
  "title": "string",
  "description": "string | null",
  "completed": "boolean",
  "priority": "'high' | 'medium' | 'low'",
  "tags": "string[]",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Endpoints

### GET /api/tasks/search
**Description**: Search tasks by keyword
**Parameters**:
- `q` (query): Keyword to search for in title or description
- `priority` (optional): Filter by priority level
- `tags` (optional): Filter by tags (comma-separated)
- `completed` (optional): Filter by completion status
- `sort_by` (optional): Field to sort by (priority, title, completed)
- `ascending` (optional): Sort order (true/false, default: false)

**Response**:
```
{
  "tasks": "[Task Object]",
  "total_count": "integer",
  "query_time_ms": "integer"
}
```

### POST /api/tasks
**Description**: Create a new task with priority and tags
**Body**:
```
{
  "title": "string",
  "description": "string | null",
  "priority": "'high' | 'medium' | 'low' | null",
  "tags": "string[] | null"
}
```

**Response**:
```
{
  "task": "Task Object",
  "message": "string"
}
```

### PUT /api/tasks/{id}
**Description**: Update a task's priority, tags, or other properties
**Body**:
```
{
  "title": "string | undefined",
  "description": "string | null | undefined",
  "completed": "boolean | undefined",
  "priority": "'high' | 'medium' | 'low' | null | undefined",
  "tags": "string[] | null | undefined"
}
```

**Response**:
```
{
  "task": "Task Object",
  "message": "string"
}
```

### GET /api/tasks/filter
**Description**: Filter tasks by multiple criteria
**Parameters**:
- `priority` (optional): Filter by priority level
- `tags` (optional): Filter by tags (comma-separated)
- `completed` (optional): Filter by completion status
- `sort_by` (optional): Field to sort by (priority, title, completed)
- `ascending` (optional): Sort order (true/false, default: false)

**Response**:
```
{
  "tasks": "[Task Object]",
  "total_count": "integer",
  "filters_applied": "object"
}
```

## Error Responses
All endpoints may return the following error responses:

### 400 Bad Request
```
{
  "error": "string",
  "details": "object"
}
```

### 404 Not Found
```
{
  "error": "Task not found"
}
```

### 500 Internal Server Error
```
{
  "error": "Internal server error"
}
```

## Validation Rules
- Priority must be one of "high", "medium", or "low"
- Each tag must be alphanumeric with hyphens/underscores allowed
- Each tag must be 50 characters or less
- Title is required and must be at least 1 character