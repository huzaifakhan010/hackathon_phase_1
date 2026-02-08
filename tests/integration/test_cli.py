"""
Integration tests for the CLI functionality in the Evolution of Todo application.

This module contains integration tests for the CLI interface and its interaction with the TaskService.
"""
import pytest
import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.interface import TodoCLI
from src.models.task import Task, TaskStatus, TaskPriority
from src.utils.helpers import generate_id


class TestTodoCLI:
    """Test cases for the TodoCLI."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
    
    def test_do_add_basic_task(self):
        """Test adding a basic task via CLI."""
        task_title = "Test CLI Task"
        task_id = generate_id()
        
        # Mock the generate_id function to return a predictable ID
        with patch('src.cli.interface.generate_id', return_value=task_id):
            # Capture the output
            captured_output = io.StringIO()
            sys.stdout = captured_output
            
            # Call the do_add method
            self.cli.do_add(f'"{task_title}"')
            
            # Restore stdout
            sys.stdout = sys.__stdout__
            
            # Check that the task was added
            output = captured_output.getvalue()
            assert f"Task added: {task_title}" in output
            assert task_id in output
            
            # Verify the task exists in the service
            task = self.cli.task_service.get_task(task_id)
            assert task is not None
            assert task.title == task_title
            assert task.status == TaskStatus.PENDING  # Default status
    
    def test_do_add_task_with_description_and_priority(self):
        """Test adding a task with description and priority via CLI."""
        task_title = "Test CLI Task"
        task_description = "Test description for CLI task"
        task_priority = "high"
        task_id = generate_id()
        
        with patch('src.cli.interface.generate_id', return_value=task_id):
            captured_output = io.StringIO()
            sys.stdout = captured_output
            
            self.cli.do_add(f'"{task_title}" "{task_description}" {task_priority}')
            
            sys.stdout = sys.__stdout__
            
            output = captured_output.getvalue()
            assert f"Task added: {task_title}" in output
            
            # Verify the task properties
            task = self.cli.task_service.get_task(task_id)
            assert task is not None
            assert task.title == task_title
            assert task.description == task_description
            assert task.priority == TaskPriority.HIGH
    
    def test_do_list_all_tasks(self):
        """Test listing all tasks via CLI."""
        # Add some tasks
        task1 = Task(id=generate_id(), title="Task 1", status=TaskStatus.PENDING)
        task2 = Task(id=generate_id(), title="Task 2", status=TaskStatus.COMPLETED)
        
        self.cli.task_service.create_task(task1)
        self.cli.task_service.create_task(task2)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_list("")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Found 2 task(s)" in output
        assert task1.title in output
        assert task2.title in output
    
    def test_do_list_filtered_by_status(self):
        """Test listing tasks filtered by status via CLI."""
        # Add tasks with different statuses
        task1 = Task(id=generate_id(), title="Pending Task", status=TaskStatus.PENDING)
        task2 = Task(id=generate_id(), title="Completed Task", status=TaskStatus.COMPLETED)
        
        self.cli.task_service.create_task(task1)
        self.cli.task_service.create_task(task2)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_list("completed")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Found 1 task(s)" in output
        assert "Completed Task" in output
        assert "Pending Task" not in output
    
    def test_do_list_filtered_by_priority(self):
        """Test listing tasks filtered by priority via CLI."""
        # Add tasks with different priorities
        task1 = Task(id=generate_id(), title="Low Priority Task", priority=TaskPriority.LOW)
        task2 = Task(id=generate_id(), title="High Priority Task", priority=TaskPriority.HIGH)
        
        self.cli.task_service.create_task(task1)
        self.cli.task_service.create_task(task2)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_list("high")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Found 1 task(s)" in output
        assert "High Priority Task" in output
        assert "Low Priority Task" not in output
    
    def test_do_complete_task(self):
        """Test marking a task as completed via CLI."""
        task = Task(id=generate_id(), title="Task to Complete")
        self.cli.task_service.create_task(task)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_complete(task.id)
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert f"Task '{task.title}' marked as completed." in output
        
        # Verify the task status was updated
        updated_task = self.cli.task_service.get_task(task.id)
        assert updated_task.status == TaskStatus.COMPLETED
    
    def test_do_complete_nonexistent_task(self):
        """Test marking a nonexistent task as completed."""
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_complete("nonexistent-id")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Task with ID 'nonexistent-id' not found." in output
    
    def test_do_delete_task(self):
        """Test deleting a task via CLI."""
        task = Task(id=generate_id(), title="Task to Delete")
        self.cli.task_service.create_task(task)
        
        # Verify task exists before deletion
        assert self.cli.task_service.get_task(task.id) is not None
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_delete(task.id)
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert f"Task with ID '{task.id}' deleted." in output
        
        # Verify task no longer exists
        assert self.cli.task_service.get_task(task.id) is None
    
    def test_do_delete_nonexistent_task(self):
        """Test deleting a nonexistent task."""
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_delete("nonexistent-id")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Task with ID 'nonexistent-id' not found." in output
    
    def test_do_update_task_title(self):
        """Test updating a task's title via CLI."""
        task = Task(id=generate_id(), title="Original Title")
        self.cli.task_service.create_task(task)
        
        new_title = "Updated Title"
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_update(f"{task.id} title {new_title}")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert f"Task '{new_title}' updated." in output
        
        # Verify the task title was updated
        updated_task = self.cli.task_service.get_task(task.id)
        assert updated_task.title == new_title
    
    def test_do_update_task_priority(self):
        """Test updating a task's priority via CLI."""
        task = Task(id=generate_id(), title="Task", priority=TaskPriority.MEDIUM)
        self.cli.task_service.create_task(task)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_update(f"{task.id} priority high")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert f"Task '{task.title}' updated." in output
        
        # Verify the task priority was updated
        updated_task = self.cli.task_service.get_task(task.id)
        assert updated_task.priority == TaskPriority.HIGH
    
    def test_do_update_invalid_priority(self):
        """Test updating a task with invalid priority."""
        task = Task(id=generate_id(), title="Task")
        self.cli.task_service.create_task(task)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_update(f"{task.id} priority invalid_priority")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Invalid priority." in output
    
    def test_do_search_tasks(self):
        """Test searching tasks via CLI."""
        task1 = Task(id=generate_id(), title="Grocery Shopping", description="Buy milk and eggs")
        task2 = Task(id=generate_id(), title="Work Project", description="Finish report")
        task3 = Task(id=generate_id(), title="Personal Task", description="Call the doctor about groceries")
        
        self.cli.task_service.create_task(task1)
        self.cli.task_service.create_task(task2)
        self.cli.task_service.create_task(task3)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_search("groceries")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Found 2 task(s)" in output
        assert task1.title in output
        assert task3.title in output
        assert task2.title not in output
    
    def test_do_sort_by_priority(self):
        """Test sorting tasks by priority via CLI."""
        task_low = Task(id=generate_id(), title="Low Priority Task", priority=TaskPriority.LOW)
        task_high = Task(id=generate_id(), title="High Priority Task", priority=TaskPriority.HIGH)
        task_medium = Task(id=generate_id(), title="Medium Priority Task", priority=TaskPriority.MEDIUM)
        
        self.cli.task_service.create_task(task_low)
        self.cli.task_service.create_task(task_high)
        self.cli.task_service.create_task(task_medium)
        
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        self.cli.do_sort("priority")
        
        sys.stdout = sys.__stdout__
        
        output = captured_output.getvalue()
        assert "Tasks sorted by priority" in output
        # By default, should show highest priority first
        lines = output.split('\n')
        # Find the lines with task titles
        task_lines = [line for line in lines if "Priority Task" in line]
        # High priority should appear first in the output
        assert "High Priority Task" in task_lines[0] if task_lines else False
    
    def test_do_quit(self):
        """Test quitting the CLI."""
        # The do_quit method should return True to exit the cmdloop
        result = self.cli.do_quit("")
        assert result is True
    
    def test_do_exit(self):
        """Test exiting the CLI."""
        # The do_exit method should return True to exit the cmdloop
        result = self.cli.do_exit("")
        assert result is True