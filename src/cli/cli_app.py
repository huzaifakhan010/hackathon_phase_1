"""
CLI application for the Todo application with enhanced features.
"""
from typing import List
from src.models.todo_list import TodoList
from src.lib.utils import safe_str_input, safe_int_input


class TodoCLIApp:
    """
    Command Line Interface for the Todo application with enhanced features.
    """

    def __init__(self):
        """
        Initialize the CLI application.
        """
        self.todo_list = TodoList()
        self.running = True

    def run(self):
        """
        Run the CLI application loop.
        """
        print("Welcome to the Enhanced Todo Application!")
        print("Manage your tasks with priorities, tags, search, and filter capabilities.")

        while self.running:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip().lower()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.mark_complete()
            elif choice == '5':
                self.delete_task()
            elif choice == '6':
                self.search_tasks()
            elif choice == '7':
                self.filter_tasks()
            elif choice == '8':
                self.sort_tasks()
            elif choice == '9':
                self.exit_app()
            else:
                print("Invalid choice. Please try again.")

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n" + "="*50)
        print("TODO APPLICATION MENU")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Delete Task")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Sort Tasks")
        print("9. Exit")
        print("="*50)

    def add_task(self):
        """
        Add a new task with priority and tags.
        """
        print("\n--- ADD NEW TASK ---")
        
        # Get title
        title = safe_str_input("Enter task title: ")
        if title is None:
            print("Task creation cancelled.")
            return

        # Get description
        description = safe_str_input("Enter task description (optional, press Enter to skip): ", allow_empty=True)
        if description is None:
            print("Task creation cancelled.")
            return

        # Get priority
        print("Select priority level:")
        print("1. High")
        print("2. Medium (default)")
        print("3. Low")
        priority_choice = input("Enter choice (1-3, default 2): ").strip()
        
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_choice, "medium")

        # Get tags
        tags_input = safe_str_input("Enter tags (comma-separated, optional, press Enter to skip): ", allow_empty=True)
        if tags_input is None:
            print("Task creation cancelled.")
            return
            
        tags = []
        if tags_input:
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

        try:
            task = self.todo_list.add_task(title, description, priority, tags)
            print(f"\nTask added successfully!")
            print(f"ID: {task.id} | [{task.priority.upper()}] {task.title} | Tags: {', '.join(task.tags) if task.tags else 'None'}")
        except ValueError as e:
            print(f"Error adding task: {e}")

    def view_tasks(self):
        """
        View all tasks in the list.
        """
        print("\n--- ALL TASKS ---")
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            print(task)

    def update_task(self):
        """
        Update an existing task's details.
        """
        print("\n--- UPDATE TASK ---")
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("No tasks found to update.")
            return

        print("Current tasks:")
        for task in tasks:
            print(f"{task.id}. {task.title}")

        task_id = safe_int_input("Enter task ID to update: ")
        if task_id is None:
            print("Task update cancelled.")
            return

        task = self.todo_list.get_task_by_id(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        print(f"Updating task: {task.title}")
        
        # Get new title
        new_title = safe_str_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ", allow_empty=True)
        if new_title is None:
            print("Task update cancelled.")
            return
        if not new_title:
            new_title = None

        # Get new description
        new_description = safe_str_input(f"Enter new description (current: '{task.description}', press Enter to keep current): ", allow_empty=True)
        if new_description is None:
            print("Task update cancelled.")
            return
        if not new_description:
            new_description = None

        # Get new priority
        print(f"Current priority: {task.priority}")
        print("Select new priority level (or press Enter to keep current):")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        priority_choice = input("Enter choice (1-3, or press Enter to keep current): ").strip()
        
        new_priority = None
        if priority_choice:
            priority_map = {"1": "high", "2": "medium", "3": "low"}
            if priority_choice in priority_map:
                new_priority = priority_map[priority_choice]
            else:
                print("Invalid priority choice. Keeping current priority.")
                new_priority = None

        # Get new tags
        current_tags = ', '.join(task.tags) if task.tags else 'None'
        tags_input = safe_str_input(f"Enter new tags (comma-separated, current: '{current_tags}', press Enter to keep current): ", allow_empty=True)
        if tags_input is None:
            print("Task update cancelled.")
            return
            
        new_tags = None
        if tags_input:
            new_tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        elif tags_input == "":
            # Empty string means keep current tags
            new_tags = None

        try:
            updated = self.todo_list.update_task(
                task_id, 
                new_title=new_title, 
                new_description=new_description, 
                new_priority=new_priority, 
                new_tags=new_tags
            )
            
            if updated:
                updated_task = self.todo_list.get_task_by_id(task_id)
                print(f"\nTask updated successfully!")
                print(updated_task)
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error updating task: {e}")

    def mark_complete(self):
        """
        Mark a task as complete.
        """
        print("\n--- MARK TASK COMPLETE ---")
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{status} {task.id}. [{task.priority.upper()}] {task.title}")

        task_id = safe_int_input("Enter task ID to mark complete: ")
        if task_id is None:
            print("Operation cancelled.")
            return

        marked = self.todo_list.mark_complete(task_id)
        if marked:
            print(f"Task {task_id} marked as complete.")
        else:
            print(f"Task with ID {task_id} not found.")

    def delete_task(self):
        """
        Delete a task.
        """
        print("\n--- DELETE TASK ---")
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("No tasks found to delete.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"{status} {task.id}. [{task.priority.upper()}] {task.title}")

        task_id = safe_int_input("Enter task ID to delete: ")
        if task_id is None:
            print("Operation cancelled.")
            return

        deleted = self.todo_list.delete_task(task_id)
        if deleted:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Task with ID {task_id} not found.")

    def search_tasks(self):
        """
        Search tasks by keyword.
        """
        print("\n--- SEARCH TASKS ---")
        keyword = safe_str_input("Enter keyword to search: ")
        if keyword is None:
            print("Search cancelled.")
            return

        results = self.todo_list.search_tasks(keyword)
        
        if not results:
            print(f"No tasks found containing '{keyword}'.")
            return

        print(f"\nFound {len(results)} task(s) containing '{keyword}':")
        for task in results:
            print(task)

    def filter_tasks(self):
        """
        Filter tasks by priority, tags, or completion status.
        """
        print("\n--- FILTER TASKS ---")
        
        # Get filter options
        print("Filter by priority? (current: none)")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        print("Press Enter to skip priority filter")
        priority_choice = input("Enter choice (1-3, or Enter to skip): ").strip()
        
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_choice)

        tags_input = safe_str_input("Filter by tags (comma-separated, press Enter to skip): ", allow_empty=True)
        tags = None
        if tags_input:
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

        print("Filter by completion status?")
        print("1. Completed")
        print("2. Incomplete")
        print("Press Enter to skip completion filter")
        status_choice = input("Enter choice (1-2, or Enter to skip): ").strip()
        
        completed = None
        if status_choice == "1":
            completed = True
        elif status_choice == "2":
            completed = False

        results = self.todo_list.filter_tasks(priority=priority, tags=tags, completed=completed)
        
        if not results:
            print("No tasks match the filter criteria.")
            return

        print(f"\nFound {len(results)} task(s) matching filter criteria:")
        for task in results:
            print(task)

    def sort_tasks(self):
        """
        Sort tasks by priority, title, or completion status.
        """
        print("\n--- SORT TASKS ---")
        print("Sort by:")
        print("1. Priority (default)")
        print("2. Title")
        print("3. Completion status")
        sort_choice = input("Enter choice (1-3, default 1): ").strip()
        
        sort_map = {"1": "priority", "2": "title", "3": "completed"}
        sort_by = sort_map.get(sort_choice, "priority")

        print("Sort order:")
        print("1. Ascending (default)")
        print("2. Descending")
        order_choice = input("Enter choice (1-2, default 1): ").strip()
        
        ascending = order_choice != "2"

        sorted_tasks = self.todo_list.sort_tasks(sort_by=sort_by, ascending=ascending)
        
        if not sorted_tasks:
            print("No tasks to sort.")
            return

        print(f"\nTasks sorted by {sort_by} ({'ascending' if ascending else 'descending'}):")
        for task in sorted_tasks:
            print(task)

    def exit_app(self):
        """
        Exit the application.
        """
        print("Thank you for using the Enhanced Todo Application!")
        self.running = False