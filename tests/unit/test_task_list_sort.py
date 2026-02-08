"""
Unit tests for the TodoList model with sort functionality.
"""
import pytest
from src.models.todo_list import TodoList


class TestTodoListSort:
    """Test cases for the TodoList sort functionality."""

    def setup_method(self):
        """Set up a TodoList with sample tasks for testing."""
        self.todo_list = TodoList()
        
        # Add sample tasks with different properties for sorting
        # IDs are added in order: 1, 2, 3, 4, 5
        self.todo_list.add_task("Zebra task", "Description for Zebra", priority="low", tags=["zoo"])
        self.todo_list.add_task("Apple task", "Description for Apple", priority="high", tags=["fruit"])
        self.todo_list.add_task("Mango task", "Description for Mango", priority="medium", tags=["fruit"])
        self.todo_list.add_task("Banana task", "Description for Banana", priority="low", tags=["fruit"])
        self.todo_list.add_task("Carrot task", "Description for Carrot", priority="high", tags=["vegetable"])

    def test_sort_by_priority_ascending(self):
        """Test sorting tasks by priority in ascending order (low to high)."""
        sorted_tasks = self.todo_list.sort_tasks(sort_by="priority", ascending=True)
        
        # Expected order: low, low, medium, high, high
        expected_priorities = ["low", "low", "medium", "high", "high"]
        actual_priorities = [task.priority for task in sorted_tasks]
        
        assert actual_priorities == expected_priorities

    def test_sort_by_priority_descending(self):
        """Test sorting tasks by priority in descending order (high to low)."""
        sorted_tasks = self.todo_list.sort_tasks(sort_by="priority", ascending=False)
        
        # Expected order: high, high, medium, low, low
        expected_priorities = ["high", "high", "medium", "low", "low"]
        actual_priorities = [task.priority for task in sorted_tasks]
        
        assert actual_priorities == expected_priorities

    def test_sort_by_title_ascending(self):
        """Test sorting tasks by title in ascending order."""
        sorted_tasks = self.todo_list.sort_tasks(sort_by="title", ascending=True)
        
        # Expected order: Apple task, Banana task, Carrot task, Mango task, Zebra task
        expected_titles = [
            "Apple task", "Banana task", "Carrot task", "Mango task", "Zebra task"
        ]
        actual_titles = [task.title for task in sorted_tasks]
        
        assert actual_titles == expected_titles

    def test_sort_by_title_descending(self):
        """Test sorting tasks by title in descending order."""
        sorted_tasks = self.todo_list.sort_tasks(sort_by="title", ascending=False)
        
        # Expected order: Zebra task, Mango task, Carrot task, Banana task, Apple task
        expected_titles = [
            "Zebra task", "Mango task", "Carrot task", "Banana task", "Apple task"
        ]
        actual_titles = [task.title for task in sorted_tasks]
        
        assert actual_titles == expected_titles

    def test_sort_by_completed_status_ascending(self):
        """Test sorting tasks by completion status in ascending order (False, then True)."""
        # Mark some tasks as complete
        self.todo_list.mark_complete(2)  # Apple task
        self.todo_list.mark_complete(4)  # Banana task
        
        sorted_tasks = self.todo_list.sort_tasks(sort_by="completed", ascending=True)
        
        # Expected order: incomplete tasks first, then complete tasks
        expected_completion = [False, False, False, True, True]
        actual_completion = [task.completed for task in sorted_tasks]
        
        assert actual_completion == expected_completion

    def test_sort_by_completed_status_descending(self):
        """Test sorting tasks by completion status in descending order (True, then False)."""
        # Mark some tasks as complete
        self.todo_list.mark_complete(2)  # Apple task
        self.todo_list.mark_complete(4)  # Banana task
        
        sorted_tasks = self.todo_list.sort_tasks(sort_by="completed", ascending=False)
        
        # Expected order: complete tasks first, then incomplete tasks
        expected_completion = [True, True, False, False, False]
        actual_completion = [task.completed for task in sorted_tasks]
        
        assert actual_completion == expected_completion

    def test_sort_with_invalid_sort_by_falls_back_to_priority(self):
        """Test that invalid sort_by parameter falls back to priority sorting."""
        sorted_tasks = self.todo_list.sort_tasks(sort_by="invalid_attribute", ascending=False)
        
        # Should sort by priority in descending order (high to low)
        expected_priorities = ["high", "high", "medium", "low", "low"]
        actual_priorities = [task.priority for task in sorted_tasks]
        
        assert actual_priorities == expected_priorities

    def test_sort_empty_list(self):
        """Test sorting an empty task list."""
        empty_todo_list = TodoList()
        sorted_tasks = empty_todo_list.sort_tasks()
        
        assert len(sorted_tasks) == 0

    def test_sort_single_task(self):
        """Test sorting a list with a single task."""
        single_task_list = TodoList()
        single_task_list.add_task("Single task", "Just one", priority="medium")
        
        sorted_tasks = single_task_list.sort_tasks()
        
        assert len(sorted_tasks) == 1
        assert sorted_tasks[0].title == "Single task"