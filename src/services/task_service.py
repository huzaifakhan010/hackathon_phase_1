"""
TaskService for the Evolution of Todo application.

This module implements the business logic for task management,
including CRUD operations, state transitions, and recurrence logic.
"""
from datetime import datetime
from typing import Dict, List, Optional
from src.models.task import Task, TaskStatus, TaskPriority
from src.models.recurrence_rule import RecurrenceRule


class TaskService:
    """
    Service class for managing tasks in the todo application.
    
    Provides methods for creating, retrieving, updating, and deleting tasks,
    as well as implementing state transition logic and recurrence handling.
    """
    
    def __init__(self):
        """Initialize the TaskService with an empty in-memory store."""
        self._tasks: Dict[str, Task] = {}
        self._recurrence_rules: Dict[str, RecurrenceRule] = {}
        self._next_id = 1  # For auto-incrementing task IDs
    
    def create_task_with_auto_id(self, title: str, description: Optional[str] = None, 
                                 status: TaskStatus = TaskStatus.PENDING, 
                                 priority: TaskPriority = TaskPriority.MEDIUM,
                                 tags: Optional[List[str]] = None,
                                 due_date: Optional[datetime] = None,
                                 recurrence_pattern: Optional[str] = None) -> Task:
        """
        Create a new task with auto-incrementing ID.

        Args:
            title: Title of the task
            description: Optional description of the task
            status: Initial status of the task
            priority: Priority level of the task
            tags: List of tags for the task
            due_date: Optional due date for the task
            recurrence_pattern: Optional recurrence pattern for the task

        Returns:
            The created task with auto-incrementing ID and updated timestamps
        """
        if tags is None:
            tags = []
        
        task_id = str(self._next_id)
        self._next_id += 1
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            tags=tags,
            due_date=due_date,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            recurrence_pattern=recurrence_pattern
        )
        
        self._tasks[task.id] = task
        return task
    
    def create_task(self, task: Task) -> Task:
        """
        Create a new task.

        Args:
            task: The task to create

        Returns:
            The created task with updated timestamps
        """
        task.created_at = datetime.now()
        task.updated_at = datetime.now()
        self._tasks[task.id] = task
        return task
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            A list of all tasks
        """
        return list(self._tasks.values())
    
    def update_task(self, task_id: str, updated_task: Task) -> Optional[Task]:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            updated_task: The updated task object
            
        Returns:
            The updated task if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None
        
        updated_task.updated_at = datetime.now()
        self._tasks[task_id] = updated_task
        return updated_task
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_task_completed(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as completed.
        
        Args:
            task_id: The ID of the task to mark as completed
            
        Returns:
            The updated task if successful, None if task doesn't exist
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        task.mark_completed()
        return task
    
    def mark_task_in_progress(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as in-progress.
        
        Args:
            task_id: The ID of the task to mark as in-progress
            
        Returns:
            The updated task if successful, None if task doesn't exist
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        task.mark_in_progress()
        return task
    
    def mark_task_pending(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as pending.
        
        Args:
            task_id: The ID of the task to mark as pending
            
        Returns:
            The updated task if successful, None if task doesn't exist
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        task.mark_pending()
        return task
    
    def filter_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """
        Filter tasks by their status.
        
        Args:
            status: The status to filter by
            
        Returns:
            A list of tasks with the specified status
        """
        return [task for task in self._tasks.values() if task.status == status]
    
    def filter_tasks_by_priority(self, priority: str) -> List[Task]:
        """
        Filter tasks by their priority.
        
        Args:
            priority: The priority to filter by
            
        Returns:
            A list of tasks with the specified priority
        """
        return [task for task in self._tasks.values() if task.priority.value == priority]
    
    def filter_tasks_by_tag(self, tag: str) -> List[Task]:
        """
        Filter tasks by a specific tag.
        
        Args:
            tag: The tag to filter by
            
        Returns:
            A list of tasks containing the specified tag
        """
        return [task for task in self._tasks.values() if tag in task.tags]
    
    def search_tasks(self, query: str) -> List[Task]:
        """
        Search tasks by title or description.
        
        Args:
            query: The search query string
            
        Returns:
            A list of tasks matching the search query
        """
        query_lower = query.lower()
        return [
            task for task in self._tasks.values()
            if query_lower in task.title.lower() or 
            (task.description and query_lower in task.description.lower())
        ]
    
    def sort_tasks_by_due_date(self, ascending: bool = True) -> List[Task]:
        """
        Sort tasks by due date.
        
        Args:
            ascending: Whether to sort in ascending order (default True)
            
        Returns:
            A list of tasks sorted by due date
        """
        return sorted(
            self._tasks.values(),
            key=lambda t: t.due_date if t.due_date else datetime.max,
            reverse=not ascending
        )
    
    def sort_tasks_by_priority(self, ascending: bool = False) -> List[Task]:
        """
        Sort tasks by priority.
        
        Args:
            ascending: Whether to sort in ascending order (default False - highest priority first)
            
        Returns:
            A list of tasks sorted by priority
        """
        priority_order = {'urgent': 0, 'high': 1, 'medium': 2, 'low': 3}
        return sorted(
            self._tasks.values(),
            key=lambda t: priority_order.get(t.priority.value, 4),
            reverse=not ascending
        )
    
    def sort_tasks_by_created_date(self, ascending: bool = True) -> List[Task]:
        """
        Sort tasks by creation date.
        
        Args:
            ascending: Whether to sort in ascending order (default True)
            
        Returns:
            A list of tasks sorted by creation date
        """
        return sorted(
            self._tasks.values(),
            key=lambda t: t.created_at,
            reverse=not ascending
        )
    
    def create_recurrence_rule(self, rule: RecurrenceRule) -> RecurrenceRule:
        """
        Create a new recurrence rule.
        
        Args:
            rule: The recurrence rule to create
            
        Returns:
            The created recurrence rule
        """
        self._recurrence_rules[rule.id] = rule
        return rule
    
    def get_recurrence_rule(self, rule_id: str) -> Optional[RecurrenceRule]:
        """
        Retrieve a recurrence rule by its ID.
        
        Args:
            rule_id: The ID of the recurrence rule to retrieve
            
        Returns:
            The recurrence rule if found, None otherwise
        """
        return self._recurrence_rules.get(rule_id)
    
    def process_recurring_tasks(self):
        """
        Process recurring tasks and create new instances as needed.
        
        This method checks all tasks with recurrence patterns and creates
        new tasks based on their recurrence rules.
        """
        current_time = datetime.now()
        
        # Get all tasks that have a recurrence pattern
        recurring_tasks = [
            task for task in self._tasks.values()
            if task.recurrence_pattern and task.status == TaskStatus.COMPLETED
        ]
        
        for task in recurring_tasks:
            # In a real implementation, we would parse the recurrence pattern
            # and determine if a new task should be created based on the current time
            # For now, we'll just create a placeholder implementation
            self._create_next_occurrence(task, current_time)
    
    def _create_next_occurrence(self, task: Task, current_time: datetime):
        """
        Create the next occurrence of a recurring task.
        
        Args:
            task: The completed recurring task
            current_time: The current time to calculate the next occurrence
        """
        # This is a simplified implementation
        # A full implementation would parse the recurrence pattern
        # and calculate the next occurrence date based on the pattern
        
        # For now, we'll just create a new task with a modified title
        # to represent the next occurrence
        import uuid
        new_task = Task(
            id=str(uuid.uuid4()),
            title=f"{task.title} (Next Occurrence)",
            description=task.description,
            status=TaskStatus.PENDING,
            priority=task.priority,
            tags=task.tags,
            due_date=task.due_date,  # This would be updated based on recurrence pattern
            recurrence_pattern=task.recurrence_pattern
        )
        
        self.create_task(new_task)