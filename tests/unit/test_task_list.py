"""
Unit tests for the TodoList model with search and filter functionality.
"""
import pytest
from src.models.todo_list import TodoList
from src.models.task import Task


class TestTodoListSearchAndFilter:
    """Test cases for the TodoList search and filter functionality."""

    def setup_method(self):
        """Set up a TodoList with sample tasks for testing."""
        self.todo_list = TodoList()
        
        # Add sample tasks with different properties
        self.todo_list.add_task("Meeting preparation", "Prepare slides for quarterly meeting", priority="high", tags=["work", "urgent"])
        self.todo_list.add_task("Buy groceries", "Milk, eggs, bread", priority="medium", tags=["personal", "shopping"])
        self.todo_list.add_task("Fix bug", "Fix login issue in production", priority="high", tags=["work", "critical"])
        self.todo_list.add_task("Learn Python", "Complete online course", priority="low", tags=["learning"])
        self.todo_list.add_task("Call mom", "Weekly check-in", priority="medium", tags=["personal"])

    def test_search_tasks_by_title(self):
        """Test searching tasks by keyword in title."""
        results = self.todo_list.search_tasks("meeting")
        
        assert len(results) == 1
        assert results[0].title == "Meeting preparation"

    def test_search_tasks_by_description(self):
        """Test searching tasks by keyword in description."""
        results = self.todo_list.search_tasks("production")
        
        assert len(results) == 1
        assert results[0].title == "Fix bug"

    def test_search_tasks_case_insensitive(self):
        """Test that search is case insensitive."""
        results = self.todo_list.search_tasks("MEETING")
        
        assert len(results) == 1
        assert results[0].title == "Meeting preparation"

    def test_search_tasks_no_results(self):
        """Test searching for non-existent keyword."""
        results = self.todo_list.search_tasks("nonexistent")
        
        assert len(results) == 0

    def test_search_tasks_empty_keyword(self):
        """Test searching with empty keyword."""
        results = self.todo_list.search_tasks("")
        
        assert len(results) == 0

    def test_filter_tasks_by_priority(self):
        """Test filtering tasks by priority."""
        results = self.todo_list.filter_tasks(priority="high")
        
        assert len(results) == 2
        for task in results:
            assert task.priority == "high"

    def test_filter_tasks_by_tags(self):
        """Test filtering tasks by tags."""
        results = self.todo_list.filter_tasks(tags=["personal"])
        
        assert len(results) == 2
        for task in results:
            assert "personal" in task.tags

    def test_filter_tasks_by_completed_status(self):
        """Test filtering tasks by completion status."""
        # Mark one task as complete
        self.todo_list.mark_complete(1)
        
        results = self.todo_list.filter_tasks(completed=True)
        
        assert len(results) == 1
        assert results[0].completed

        results = self.todo_list.filter_tasks(completed=False)
        
        assert len(results) == 4
        for task in results:
            assert not task.completed

    def test_filter_tasks_combined_criteria(self):
        """Test filtering tasks by multiple criteria."""
        results = self.todo_list.filter_tasks(priority="high", tags=["work"])
        
        assert len(results) == 2
        for task in results:
            assert task.priority == "high"
            assert "work" in task.tags

    def test_filter_tasks_no_matches(self):
        """Test filtering with criteria that match no tasks."""
        results = self.todo_list.filter_tasks(priority="nonexistent")
        
        assert len(results) == 0

    def test_filter_tasks_none_criteria(self):
        """Test filtering with None criteria (should return all tasks)."""
        results = self.todo_list.filter_tasks(priority=None, tags=None, completed=None)
        
        assert len(results) == 5  # All tasks