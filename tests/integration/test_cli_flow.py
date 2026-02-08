"""
Integration tests for the Todo Application CLI flow.
"""
import unittest
import io
import sys
from unittest.mock import patch, MagicMock
from src.services.cli_service import CliService
from src.models.todo_list import TodoList


class TestCliServiceIntegration(unittest.TestCase):
    """Integration tests for the CLI service."""
    
    def setUp(self):
        """Set up a fresh CliService instance for each test."""
        self.cli_service = CliService()
    
    def test_full_workflow_integration(self):
        """Test the complete workflow: add, view, update, mark complete, delete."""
        # Add a task
        self.cli_service.todo_list.add_task("Initial Task", "Initial Description")
        
        # Verify the task was added
        tasks = self.cli_service.todo_list.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Initial Task")
        self.assertEqual(tasks[0].description, "Initial Description")
        self.assertFalse(tasks[0].completed)
        
        # Update the task
        task_id = tasks[0].id
        updated = self.cli_service.todo_list.update_task(task_id, "Updated Task", "Updated Description")
        self.assertTrue(updated)
        
        # Verify the task was updated
        updated_task = self.cli_service.todo_list.get_task_by_id(task_id)
        self.assertEqual(updated_task.title, "Updated Task")
        self.assertEqual(updated_task.description, "Updated Description")
        
        # Mark the task as complete
        marked = self.cli_service.todo_list.mark_complete(task_id)
        self.assertTrue(marked)
        
        # Verify the task is marked complete
        completed_task = self.cli_service.todo_list.get_task_by_id(task_id)
        self.assertTrue(completed_task.completed)
        
        # Mark the task as incomplete
        marked = self.cli_service.todo_list.mark_incomplete(task_id)
        self.assertTrue(marked)
        
        # Verify the task is marked incomplete
        incomplete_task = self.cli_service.todo_list.get_task_by_id(task_id)
        self.assertFalse(incomplete_task.completed)
        
        # Delete the task
        deleted = self.cli_service.todo_list.delete_task(task_id)
        self.assertTrue(deleted)
        
        # Verify the task was deleted
        tasks_after_delete = self.cli_service.todo_list.get_all_tasks()
        self.assertEqual(len(tasks_after_delete), 0)
        
        # Verify the task can't be found by ID
        found_task = self.cli_service.todo_list.get_task_by_id(task_id)
        self.assertIsNone(found_task)
    
    @patch('builtins.input', side_effect=['Test Task Title', 'Test Task Description'])
    def test_add_task_via_cli_method(self, mock_input):
        """Test adding a task via the CLI service method."""
        # Mock the print function to capture output
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli_service.add_task()
            
            # Verify the task was added
            tasks = self.cli_service.todo_list.get_all_tasks()
            self.assertEqual(len(tasks), 1)
            self.assertEqual(tasks[0].title, "Test Task Title")
            self.assertEqual(tasks[0].description, "Test Task Description")
    
    @patch('builtins.input', side_effect=['Test Task Title', ''])  # Empty description
    def test_add_task_with_empty_description(self, mock_input):
        """Test adding a task with an empty description."""
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli_service.add_task()
            
            # Verify the task was added with empty description
            tasks = self.cli_service.todo_list.get_all_tasks()
            self.assertEqual(len(tasks), 1)
            self.assertEqual(tasks[0].title, "Test Task Title")
            self.assertEqual(tasks[0].description, "")  # Should be empty string
    
    @patch('builtins.input', side_effect=['', 'Test Task Title', 'Test Description'])  # Empty title first, then valid inputs
    def test_add_task_handles_empty_title_retry(self, mock_input):
        """Test that adding a task handles empty title by prompting again."""
        # The safe_str_input function will loop when empty input is provided
        # and allow_empty=False (which is the case for task title)
        with patch('sys.stdout', new_callable=io.StringIO):
            # This should succeed after the user provides a valid title
            self.cli_service.add_task()

            # Verify the task was added with the second (valid) input
            tasks = self.cli_service.todo_list.get_all_tasks()
            self.assertEqual(len(tasks), 1)
            self.assertEqual(tasks[0].title, "Test Task Title")
    
    def test_view_tasks_empty_list(self):
        """Test viewing tasks when the list is empty."""
        # Ensure the list is empty
        self.assertEqual(len(self.cli_service.todo_list.get_all_tasks()), 0)
        
        # Capture the output of view_tasks
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli_service.view_tasks()
            output = mock_stdout.getvalue()
            
            # Verify the appropriate message is shown
            self.assertIn("No tasks found", output)
    
    def test_view_tasks_with_tasks(self):
        """Test viewing tasks when the list has tasks."""
        # Add some tasks
        self.cli_service.todo_list.add_task("Task 1", "Description 1")
        self.cli_service.todo_list.add_task("Task 2", "Description 2")
        
        # Capture the output of view_tasks
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli_service.view_tasks()
            output = mock_stdout.getvalue()
            
            # Verify the tasks are shown
            self.assertIn("Task 1", output)
            self.assertIn("Task 2", output)
            self.assertIn("Description 1", output)
            self.assertIn("Description 2", output)


if __name__ == '__main__':
    unittest.main()