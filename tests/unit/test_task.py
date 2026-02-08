"""
Unit tests for the Task model with priority and tags functionality.
"""
import pytest
from src.models.task import Task
from src.lib.validators import validate_priority, validate_tags


class TestTaskModel:
    """Test cases for the Task model with priority and tags functionality."""

    def test_task_creation_with_priority_and_tags(self):
        """Test creating a task with priority and tags."""
        task = Task(1, "Test Task", "Test Description", priority="high", tags=["work", "urgent"])
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.priority == "high"
        assert task.tags == ["work", "urgent"]
        assert not task.completed

    def test_task_creation_default_priority(self):
        """Test creating a task with default priority."""
        task = Task(1, "Test Task")
        
        assert task.priority == "medium"  # Default priority
        assert task.tags == []  # Default tags

    def test_task_creation_invalid_priority(self):
        """Test creating a task with invalid priority raises ValueError."""
        with pytest.raises(ValueError, match="Priority must be one of 'high', 'medium', or 'low'"):
            Task(1, "Test Task", priority="invalid")

    def test_task_creation_invalid_tags(self):
        """Test creating a task with invalid tags raises ValueError."""
        with pytest.raises(ValueError, match="Tags must be a list of valid tags"):
            Task(1, "Test Task", tags=["valid-tag", "invalid tag with space"])

    def test_task_update_priority(self):
        """Test updating task priority."""
        task = Task(1, "Test Task", priority="low")
        
        task.update(new_priority="high")
        
        assert task.priority == "high"

    def test_task_update_tags(self):
        """Test updating task tags."""
        task = Task(1, "Test Task", tags=["old-tag"])
        
        task.update(new_tags=["new-tag1", "new-tag2"])
        
        assert "new-tag1" in task.tags
        assert "new-tag2" in task.tags
        assert "old-tag" not in task.tags

    def test_add_tag(self):
        """Test adding a tag to a task."""
        task = Task(1, "Test Task")
        
        task.add_tag("new-tag")
        
        assert "new-tag" in task.tags

    def test_remove_tag(self):
        """Test removing a tag from a task."""
        task = Task(1, "Test Task", tags=["tag1", "tag2"])
        
        task.remove_tag("tag1")
        
        assert "tag1" not in task.tags
        assert "tag2" in task.tags

    def test_has_tag(self):
        """Test checking if a task has a specific tag."""
        task = Task(1, "Test Task", tags=["work", "personal"])
        
        assert task.has_tag("work")
        assert task.has_tag("personal")
        assert not task.has_tag("other")

    def test_task_string_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test Task", "Test Description", priority="high", tags=["work", "urgent"])
        
        task_str = str(task)
        
        assert "ID: 1" in task_str
        assert "[HIGH]" in task_str
        assert "Test Task" in task_str
        assert "Test Description" in task_str
        assert "work, urgent" in task_str