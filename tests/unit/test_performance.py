"""
Performance test for handling up to 1000 tasks.
"""
import time
import unittest
from src.models.todo_list import TodoList


class TestPerformance(unittest.TestCase):
    """Performance tests for handling large numbers of tasks."""
    
    def test_performance_with_1000_tasks(self):
        """Test that the application can handle up to 1000 tasks efficiently."""
        todo_list = TodoList()
        
        # Record start time
        start_time = time.time()
        
        # Add 1000 tasks
        for i in range(1000):
            todo_list.add_task(f"Task {i}", f"Description for task {i}")
        
        # Record time after adding tasks
        after_add_time = time.time()
        
        # Verify all tasks were added
        tasks = todo_list.get_all_tasks()
        self.assertEqual(len(tasks), 1000)
        
        # Test retrieving a specific task by ID
        task = todo_list.get_task_by_id(500)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, f"Task {499}")  # ID 500 corresponds to the 500th task added (index 499)
        
        # Record time after retrieval
        after_retrieve_time = time.time()
        
        # Test updating a task
        updated = todo_list.update_task(500, "Updated Task 500", "Updated description")
        self.assertTrue(updated)
        
        # Record time after update
        after_update_time = time.time()
        
        # Test deleting a task
        deleted = todo_list.delete_task(500)
        self.assertTrue(deleted)
        
        # Record final time
        end_time = time.time()
        
        # Verify the task was deleted
        tasks_after_delete = todo_list.get_all_tasks()
        self.assertEqual(len(tasks_after_delete), 999)
        
        # Verify the deleted task can't be found
        deleted_task = todo_list.get_task_by_id(500)
        self.assertIsNone(deleted_task)
        
        # Check that operations completed within reasonable time (under 1 second for all operations)
        total_time = end_time - start_time
        add_time = after_add_time - start_time
        retrieve_time = after_retrieve_time - after_add_time
        update_time = after_update_time - after_retrieve_time
        delete_time = end_time - after_update_time
        
        print(f"Performance Results:")
        print(f"  Total time for 1000 tasks: {total_time:.4f}s")
        print(f"  Time to add 1000 tasks: {add_time:.4f}s")
        print(f"  Time to retrieve task: {retrieve_time:.6f}s")
        print(f"  Time to update task: {update_time:.6f}s")
        print(f"  Time to delete task: {delete_time:.6f}s")
        
        # All operations should complete in reasonable time
        self.assertLess(total_time, 2.0, "Total operation time should be under 2 seconds")
        self.assertLess(add_time, 1.5, "Adding 1000 tasks should take under 1.5 seconds")


if __name__ == '__main__':
    unittest.main()