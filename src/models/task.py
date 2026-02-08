"""
Task model for the Evolution of Todo application.

This module defines the Task entity with all required fields, validation rules,
and state transition logic as specified in the data model.
"""
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class TaskStatus(str, Enum):
    """Enumeration of possible task statuses."""
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"


class TaskPriority(str, Enum):
    """Enumeration of possible task priorities."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Task(BaseModel):
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Unique identifier for the task
        title: Task description (required, 1-200 characters)
        description: Optional detailed description
        status: Current status of the task (pending, in-progress, completed)
        priority: Priority level (low, medium, high, urgent)
        tags: List of categories/labels for the task
        due_date: Optional deadline for the task
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last updated
        completed_at: Optional timestamp when the task was completed
        recurrence_pattern: Optional recurrence rule for recurring tasks
    """
    
    id: str = Field(default="")
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING
    priority: TaskPriority = TaskPriority.MEDIUM
    tags: List[str] = []
    due_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    recurrence_pattern: Optional[str] = None
    
    @field_validator('title')
    def validate_title(cls, v):
        """Validate that title is between 1-200 characters."""
        if len(v) < 1 or len(v) > 200:
            raise ValueError('Title must be between 1 and 200 characters')
        return v
    
    @field_validator('due_date')
    def validate_due_date(cls, v):
        """Validate that due date is in the future if provided."""
        if v and v < datetime.now():
            raise ValueError('Due date must be in the future')
        return v
    
    def mark_completed(self):
        """Mark the task as completed and update timestamps."""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()
        
        # If this is a recurring task, generate the next occurrence
        if self.recurrence_pattern:
            self._generate_next_occurrence()
    
    def mark_in_progress(self):
        """Mark the task as in-progress and update timestamp."""
        if self.status != TaskStatus.COMPLETED:
            self.status = TaskStatus.IN_PROGRESS
            self.updated_at = datetime.now()
    
    def mark_pending(self, force=False):
        """
        Mark the task as pending and update timestamp.
        
        Args:
            force: If True, forces the transition even if the task is completed.
                   This is useful for recurring tasks that need to be reset.
        """
        was_completed = (self.status == TaskStatus.COMPLETED)
        if self.status != TaskStatus.COMPLETED or force:
            self.status = TaskStatus.PENDING
            if was_completed:
                # Reset completion time when transitioning from completed
                self.completed_at = None
            self.updated_at = datetime.now()
    
    @property
    def completed(self) -> bool:
        """
        Property to check if the task is completed.
        
        Returns:
            True if the task status is COMPLETED, False otherwise
        """
        return self.status == TaskStatus.COMPLETED

    def update(self, new_title=None, new_description=None, new_priority=None, new_tags=None):
        """
        Update the task with new values.
        
        Args:
            new_title: New title for the task
            new_description: New description for the task
            new_priority: New priority for the task
            new_tags: New tags for the task
        """
        if new_title is not None:
            self.title = new_title
        if new_description is not None:
            self.description = new_description
        if new_priority is not None:
            if isinstance(new_priority, str):
                new_priority = new_priority.lower()
                if new_priority in [p.value for p in TaskPriority]:
                    self.priority = TaskPriority(new_priority)
                else:
                    raise ValueError(f"Priority must be one of {[p.value for p in TaskPriority]}")
            else:
                self.priority = new_priority
        if new_tags is not None:
            self.tags = new_tags
        self.updated_at = datetime.now()

    def _generate_next_occurrence(self):
        """
        Generate the next occurrence of a recurring task based on the recurrence pattern.
        This is a simplified implementation - a full implementation would parse
        the recurrence pattern and calculate the next occurrence date.
        """
        # This is a placeholder implementation
        # A full implementation would parse the recurrence pattern
        # and create a new task with the next occurrence date
        pass