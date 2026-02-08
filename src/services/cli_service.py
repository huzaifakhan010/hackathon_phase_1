"""
CLI service for handling user interactions with the Todo application.
"""
from src.models.todo_list import TodoList
from src.lib.utils import validate_task_title, validate_task_id, safe_int_input, safe_str_input


class CliService:
    """
    Handles user interactions with the Todo application via CLI.
    
    Attributes:
        todo_list (TodoList): The TodoList instance to manage tasks
    """
    
    def __init__(self):
        """
        Initialize the CLI service with a new TodoList.
        """
        self.todo_list = TodoList()
    
    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*40)
        print("         TODO APPLICATION MENU")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as Complete")
        print("5. Mark Task as Incomplete")
        print("6. Delete Task")
        print("7. Exit")
        print("="*40)
    
    def add_task(self):
        """
        Handle the add task functionality.
        """
        print("\n--- Add New Task ---")
        
        # Get task title
        title = safe_str_input("Enter task title (or 'cancel' to go back): ")
        if title is None:
            print("Cancelled adding task.")
            return
        
        if not validate_task_title(title):
            print("Error: Task title cannot be empty.")
            return
        
        # Get task description (optional)
        description = safe_str_input("Enter task description (or press Enter to skip): ", allow_empty=True)
        if description is None:
            print("Cancelled adding task.")
            return
        
        # Add the task
        try:
            new_task = self.todo_list.add_task(title, description)
            print(f"Success: Task '{new_task.title}' added with ID {new_task.id}")
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def view_tasks(self):
        """
        Handle the view tasks functionality.
        """
        print("\n--- View All Tasks ---")
        tasks = self.todo_list.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"\nFound {len(tasks)} task(s):\n")
        for task in tasks:
            print(task)
    
    def update_task(self):
        """
        Handle the update task functionality.
        """
        print("\n--- Update Task ---")
        
        # Get task ID
        task_id = safe_int_input("Enter task ID to update (or 'cancel' to go back): ", 
                                "Invalid ID. Please enter a valid task ID: ")
        if task_id is None:
            print("Cancelled updating task.")
            return
        
        # Validate task ID
        if not validate_task_id(task_id, self.todo_list):
            print(f"Error: Task with ID {task_id} does not exist.")
            return
        
        # Get new title (optional)
        print("Leave blank to keep current value.")
        new_title = safe_str_input("Enter new title (or press Enter to keep current): ", allow_empty=True)
        if new_title is None:
            print("Cancelled updating task.")
            return
        
        # Get new description (optional)
        new_description = safe_str_input("Enter new description (or press Enter to keep current): ", allow_empty=True)
        if new_description is None:
            print("Cancelled updating task.")
            return
        
        # Update the task
        try:
            # If both new_title and new_description are empty strings, nothing to update
            if new_title == "" and new_description == "":
                print("Nothing to update. Both title and description are empty.")
                return
            
            # Prepare update parameters
            update_params = {}
            if new_title != "":
                update_params['new_title'] = new_title
            if new_description != "":
                update_params['new_description'] = new_description
            
            # Perform update
            updated = self.todo_list.update_task(task_id, **update_params)
            if updated:
                print(f"Success: Task with ID {task_id} updated.")
            else:
                print(f"Error: Failed to update task with ID {task_id}.")
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def mark_task_complete(self):
        """
        Handle marking a task as complete.
        """
        print("\n--- Mark Task as Complete ---")
        
        # Get task ID
        task_id = safe_int_input("Enter task ID to mark as complete (or 'cancel' to go back): ",
                                "Invalid ID. Please enter a valid task ID: ")
        if task_id is None:
            print("Cancelled marking task as complete.")
            return
        
        # Validate task ID
        if not validate_task_id(task_id, self.todo_list):
            print(f"Error: Task with ID {task_id} does not exist.")
            return
        
        # Mark as complete
        marked = self.todo_list.mark_complete(task_id)
        if marked:
            print(f"Success: Task with ID {task_id} marked as complete.")
        else:
            print(f"Error: Failed to mark task with ID {task_id} as complete.")
    
    def mark_task_incomplete(self):
        """
        Handle marking a task as incomplete.
        """
        print("\n--- Mark Task as Incomplete ---")
        
        # Get task ID
        task_id = safe_int_input("Enter task ID to mark as incomplete (or 'cancel' to go back): ",
                                "Invalid ID. Please enter a valid task ID: ")
        if task_id is None:
            print("Cancelled marking task as incomplete.")
            return
        
        # Validate task ID
        if not validate_task_id(task_id, self.todo_list):
            print(f"Error: Task with ID {task_id} does not exist.")
            return
        
        # Mark as incomplete
        marked = self.todo_list.mark_incomplete(task_id)
        if marked:
            print(f"Success: Task with ID {task_id} marked as incomplete.")
        else:
            print(f"Error: Failed to mark task with ID {task_id} as incomplete.")
    
    def delete_task(self):
        """
        Handle the delete task functionality.
        """
        print("\n--- Delete Task ---")
        
        # Get task ID
        task_id = safe_int_input("Enter task ID to delete (or 'cancel' to go back): ",
                                "Invalid ID. Please enter a valid task ID: ")
        if task_id is None:
            print("Cancelled deleting task.")
            return
        
        # Validate task ID
        if not validate_task_id(task_id, self.todo_list):
            print(f"Error: Task with ID {task_id} does not exist.")
            return
        
        # Confirm deletion
        task = self.todo_list.get_task_by_id(task_id)
        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("Deletion cancelled.")
            return
        
        # Delete the task
        deleted = self.todo_list.delete_task(task_id)
        if deleted:
            print(f"Success: Task with ID {task_id} deleted.")
        else:
            print(f"Error: Failed to delete task with ID {task_id}.")
    
    def run(self):
        """
        Run the main CLI loop.
        """
        print("Welcome to the Todo Application!")
        
        while True:
            self.display_menu()
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.mark_task_complete()
            elif choice == '5':
                self.mark_task_incomplete()
            elif choice == '6':
                self.delete_task()
            elif choice == '7':
                print("\nThank you for using the Todo Application. Goodbye!")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 7.")
            
            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")