"""
Numbered Menu CLI interface for the Evolution of Todo application.

This module provides a numbered menu-style command-line interface for interacting with the todo application.
"""
import sys
from typing import Optional
from src.models.task import Task, TaskStatus, TaskPriority
from src.services.task_service import TaskService
from src.utils.helpers import generate_id
from src.constants import Constants


class NumberedMenuCLI:
    """Numbered menu-style command-line interface for the todo application."""

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\\n" + "="*55)
        print("TODO APPLICATION MENU".center(55))
        print("="*55)
        print("1. Add Task – Create new todo items with title, description, priority, tags")
        print("2. View All Tasks – Display all tasks with status, priority, tags")
        print("3. Update Task – Modify existing task details")
        print("4. Mark Task Complete – Toggle task completion status")
        print("5. Delete Task – Remove tasks from the list")
        print("6. Search Tasks – Search by keyword in title or description")
        print("7. Filter Tasks – Filter by status, priority, or tags")
        print("8. Sort Tasks – Sort by priority, title, or status")
        print("9. Add Recurring Task – Create repeating tasks (e.g. weekly meeting)")
        print("10. Set Due Date & Reminder – Add deadline and reminder to task")
        print("11. Exit")
        print("="*55)

    def get_user_choice(self):
        """Get and validate user's menu choice."""
        try:
            choice = input("Enter your choice: ").strip()
            if choice.isdigit() and 1 <= int(choice) <= 11:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 11.")
                return None
        except KeyboardInterrupt:
            print("\\nExiting...")
            return 11  # Exit option

    def run(self):
        """Run the main CLI loop with numbered menu."""
        print("Welcome to the Evolution of Todo Application!")
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice is not None:
                self.handle_choice(choice)

    def handle_choice(self, choice):
        """Handle the user's menu choice."""
        if choice == 1:
            self.add_task()
        elif choice == 2:
            self.view_tasks()
        elif choice == 3:
            self.update_task()
        elif choice == 4:
            self.mark_task_complete()
        elif choice == 5:
            self.delete_task()
        elif choice == 6:
            self.search_tasks()
        elif choice == 7:
            self.filter_tasks()
        elif choice == 8:
            self.sort_tasks()
        elif choice == 9:
            self.add_recurring_task()
        elif choice == 10:
            self.set_due_date_reminder()
        elif choice == 11:
            self.exit_application()

    def add_task(self):
        """Add a new task."""
        print("\\n--- ADD TASK ---")
        title = input("Enter task title: ").strip()
        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()
        priority_input = input(f"Enter priority ({'/'.join(Constants.PRIORITY_LEVELS)}) [default: medium]: ").strip().lower()

        if priority_input and priority_input in Constants.PRIORITY_LEVELS:
            priority = TaskPriority(priority_input)
        else:
            priority = TaskPriority.MEDIUM

        created_task = self.task_service.create_task_with_auto_id(
            title=title,
            description=description if description else None,
            priority=priority
        )
        print(f"Task added: {created_task.title} (ID: {created_task.id})")

    def view_tasks(self):
        """View all tasks."""
        print("\\n--- VIEW ALL TASKS ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"Found {len(tasks)} task(s):")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. [{task.id}] {task.title}")
            print(f"   Status: {task.status.value}, Priority: {task.priority.value}")
            if task.description:
                print(f"   Description: {task.description}")
            if task.due_date:
                print(f"   Due: {task.due_date}")
            if task.tags:
                print(f"   Tags: {', '.join(task.tags)}")
            print()

    def update_task(self):
        """Update a task."""
        print("\\n--- UPDATE TASK ---")
        task_id = input("Enter task ID to update: ").strip()

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Task with ID '{task_id}' not found.")
            return

        print(f"Current task: {task.title}")
        new_title = input(f"Enter new title (current: '{task.title}'): ").strip()
        new_description = input(f"Enter new description (current: '{task.description or 'None'}'): ").strip()
        new_priority = input(f"Enter new priority ({'/'.join(Constants.PRIORITY_LEVELS)}, current: '{task.priority.value}'): ").strip().lower()

        # Update task properties if new values provided
        if new_title:
            task.title = new_title
        if new_description:
            task.description = new_description if new_description else None
        if new_priority and new_priority in Constants.PRIORITY_LEVELS:
            task.priority = TaskPriority(new_priority)

        updated_task = self.task_service.update_task(task_id, task)
        if updated_task:
            print(f"Task updated: {updated_task.title}")
        else:
            print("Failed to update task.")

    def mark_task_complete(self):
        """Mark a task as complete."""
        print("\\n--- MARK TASK COMPLETE ---")
        task_id = input("Enter task ID to mark as complete: ").strip()
        
        task = self.task_service.mark_task_completed(task_id)
        if task:
            print(f"Task '{task.title}' marked as completed.")
        else:
            print(f"Task with ID '{task_id}' not found.")

    def delete_task(self):
        """Delete a task."""
        print("\\n--- DELETE TASK ---")
        task_id = input("Enter task ID to delete: ").strip()
        
        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task with ID '{task_id}' deleted.")
        else:
            print(f"Task with ID '{task_id}' not found.")

    def search_tasks(self):
        """Search tasks by title or description."""
        print("\\n--- SEARCH TASKS ---")
        query = input("Enter search query: ").strip()
        
        if not query:
            print("Search query cannot be empty.")
            return

        tasks = self.task_service.search_tasks(query)

        if not tasks:
            print("No tasks found.")
            return

        print(f"Found {len(tasks)} task(s) matching '{query}':")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. [{task.id}] {task.title}")
            print(f"   Status: {task.status.value}, Priority: {task.priority.value}")
            if task.description:
                print(f"   Description: {task.description}")
            print()

    def filter_tasks(self):
        """Filter tasks by status or priority."""
        print("\\n--- FILTER TASKS ---")
        print("Filter by:")
        print("1. Status")
        print("2. Priority")
        
        filter_choice = input("Enter choice (1 or 2): ").strip()
        
        if filter_choice == "1":
            print(f"Available statuses: {', '.join(Constants.STATUS_VALUES)}")
            status = input("Enter status to filter by: ").strip().lower()
            if status in Constants.STATUS_VALUES:
                tasks = self.task_service.filter_tasks_by_status(TaskStatus(status))
                self._display_filtered_tasks(tasks, f"with status '{status}'")
            else:
                print("Invalid status.")
        elif filter_choice == "2":
            print(f"Available priorities: {', '.join(Constants.PRIORITY_LEVELS)}")
            priority = input("Enter priority to filter by: ").strip().lower()
            if priority in Constants.PRIORITY_LEVELS:
                tasks = self.task_service.filter_tasks_by_priority(priority)
                self._display_filtered_tasks(tasks, f"with priority '{priority}'")
            else:
                print("Invalid priority.")
        else:
            print("Invalid choice.")

    def _display_filtered_tasks(self, tasks, filter_desc):
        """Helper to display filtered tasks."""
        if not tasks:
            print(f"No tasks found {filter_desc}.")
            return

        print(f"Found {len(tasks)} task(s) {filter_desc}:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. [{task.id}] {task.title}")
            print(f"   Status: {task.status.value}, Priority: {task.priority.value}")
            print()

    def sort_tasks(self):
        """Sort tasks by various criteria."""
        print("\\n--- SORT TASKS ---")
        print("Sort by:")
        print("1. Due date")
        print("2. Priority")
        print("3. Creation date")
        
        sort_choice = input("Enter choice (1, 2, or 3): ").strip()
        order = input("Order (asc/desc) [default: asc]: ").strip().lower()
        ascending = order != "desc"
        
        if sort_choice == "1":
            tasks = self.task_service.sort_tasks_by_due_date(ascending)
            self._display_sorted_tasks(tasks, "due date")
        elif sort_choice == "2":
            tasks = self.task_service.sort_tasks_by_priority(ascending)
            self._display_sorted_tasks(tasks, "priority")
        elif sort_choice == "3":
            tasks = self.task_service.sort_tasks_by_created_date(ascending)
            self._display_sorted_tasks(tasks, "creation date")
        else:
            print("Invalid choice.")

    def _display_sorted_tasks(self, tasks, sort_type):
        """Helper to display sorted tasks."""
        if not tasks:
            print(f"No tasks to display when sorted by {sort_type}.")
            return

        print(f"Tasks sorted by {sort_type}:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. [{task.id}] {task.title}")
            print(f"   Status: {task.status.value}, Priority: {task.priority.value}")
            if task.due_date:
                print(f"   Due: {task.due_date}")
            print()

    def add_recurring_task(self):
        """Placeholder for adding recurring tasks."""
        print("\\n--- ADD RECURRING TASK (PLACEHOLDER) ---")
        print("This feature will be implemented in later phases.")
        print("Currently, you can add regular tasks using option 1.")
        input("Press Enter to continue...")

    def set_due_date_reminder(self):
        """Placeholder for setting due date and reminder."""
        print("\\n--- SET DUE DATE & REMINDER (PLACEHOLDER) ---")
        print("This feature will be implemented in later phases.")
        print("Currently, you can add tasks with due dates using option 1.")
        input("Press Enter to continue...")

    def exit_application(self):
        """Exit the application."""
        print("Thank you for using the Evolution of Todo Application!")
        self.running = False


def run_numbered_menu_cli():
    """Run the numbered menu CLI interface."""
    cli = NumberedMenuCLI()
    cli.run()