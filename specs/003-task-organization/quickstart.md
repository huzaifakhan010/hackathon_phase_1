# Quickstart Guide: Task Organization Features

## Overview
This guide explains how to use the new task organization features: priorities, tags, search, and filter/sort functionality.

## Setting Task Priority
When creating or updating a task, you can assign a priority level:
- High: For urgent tasks that need immediate attention
- Medium: For tasks of normal importance
- Low: For tasks that can be deferred

Example command:
```
add "Complete project proposal" -priority high
```

## Adding Tags to Tasks
You can add one or more tags to categorize your tasks:
```
add "Grocery shopping" -tags personal,home
```

## Searching Tasks
To search for tasks containing specific keywords:
```
search "meeting"
```
This will return all tasks with "meeting" in the title or description.

## Filtering Tasks
Filter tasks by various criteria:
- By priority: `filter -priority high`
- By completion status: `filter -completed true`
- By tags: `filter -tags work`
- Combined filters: `filter -priority high -completed false`

## Sorting Tasks
Sort your tasks in different ways:
- By priority: `sort -by priority`
- Alphabetically: `sort -by title`
- By completion status: `sort -by completed`

## Combining Operations
You can combine search, filter, and sort operations:
```
search "project" -filter priority high -sort title
```

## Validation
The system will validate your inputs:
- Priority must be "high", "medium", or "low"
- Tags must be alphanumeric with hyphens/underscores allowed
- Tags are limited to 50 characters each