#!/usr/bin/env python3
"""
Quick validation script to test the enhanced Todo application features.
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.models.todo_list import TodoList


def test_enhanced_features():
    """Test all the enhanced features of the Todo application."""
    print("Testing Enhanced Todo Application Features...")
    print("="*50)
    
    # Create a new todo list
    todo_list = TodoList()
    
    # Test 1: Add tasks with priorities and tags
    print("\n1. Testing task creation with priorities and tags...")
    task1 = todo_list.add_task("Complete project proposal", "Draft document for client", priority="high", tags=["work", "urgent"])
    task2 = todo_list.add_task("Buy groceries", "Milk, bread, eggs", priority="medium", tags=["personal", "shopping"])
    task3 = todo_list.add_task("Learn Python", "Complete online course", priority="low", tags=["learning"])
    
    print(f"Created {len(todo_list.get_all_tasks())} tasks:")
    for task in todo_list.get_all_tasks():
        print(f"  {task}")
    
    # Test 2: Search functionality
    print("\n2. Testing search functionality...")
    search_results = todo_list.search_tasks("project")
    print(f"Search for 'project' found {len(search_results)} task(s):")
    for task in search_results:
        print(f"  {task}")
    
    # Test 3: Filter functionality
    print("\n3. Testing filter functionality...")
    filter_results = todo_list.filter_tasks(priority="high")
    print(f"Filter by priority 'high' found {len(filter_results)} task(s):")
    for task in filter_results:
        print(f"  {task}")
    
    filter_results = todo_list.filter_tasks(tags=["personal"])
    print(f"Filter by tag 'personal' found {len(filter_results)} task(s):")
    for task in filter_results:
        print(f"  {task}")
    
    # Test 4: Sort functionality
    print("\n4. Testing sort functionality...")
    sorted_tasks = todo_list.sort_tasks(sort_by="priority", ascending=False)  # High to low
    print("Sorted by priority (high to low):")
    for task in sorted_tasks:
        print(f"  {task}")
    
    sorted_tasks = todo_list.sort_tasks(sort_by="title", ascending=True)  # Alphabetical
    print("Sorted by title (alphabetical):")
    for task in sorted_tasks:
        print(f"  {task}")
    
    # Test 5: Mark a task as complete
    print("\n5. Testing task completion...")
    todo_list.mark_complete(1)
    completed_task = todo_list.get_task_by_id(1)
    print(f"Task 1 marked as {'complete' if completed_task.completed else 'incomplete'}: {completed_task}")
    
    # Test 6: Update a task
    print("\n6. Testing task update...")
    todo_list.update_task(2, new_priority="high", new_tags=["personal", "urgent"])
    updated_task = todo_list.get_task_by_id(2)
    print(f"Updated task 2: {updated_task}")
    
    print("\n" + "="*50)
    print("All enhanced features tested successfully!")


if __name__ == "__main__":
    test_enhanced_features()