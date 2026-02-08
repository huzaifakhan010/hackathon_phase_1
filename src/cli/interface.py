"""
CLI interface for the Evolution of Todo application.

This module provides a command-line interface for interacting with the todo application.
"""
import cmd
import json
from typing import Optional
from src.models.task import Task, TaskStatus, TaskPriority
from src.services.task_service import TaskService
from src.utils.helpers import generate_id
from src.constants import Constants


class TodoCLI(cmd.Cmd):
    """Command-line interface for the todo application."""
    
    intro = "Welcome to the Evolution of Todo CLI. Type 'help' or '?' for a list of commands.\n"
    prompt = "(todo) "
    
    def __init__(self):
        """Initialize the CLI with a task service."""
        super().__init__()
        self.task_service = TaskService()
    
    def do_add(self, arg: str):
        """
        Add a new task.
        Usage: add <title> [description] [priority]
        Example: add "Buy groceries" "Milk, eggs, bread" high
        """
        # Use regex to properly parse quoted arguments
        import re
        args = re.findall(r'"([^"]*)"|(\S+)', arg)
        # Extract the actual string values from the regex result
        args = [match[0] or match[1] for match in args]
        
        if len(args) < 1:
            print("Usage: add <title> [description] [priority]")
            return
        
        # Extract title, description, and priority
        title = args[0]
        description = ""
        priority = Constants.DEFAULT_PRIORITY
        
        if len(args) > 1:
            # Check if the second argument is a priority
            if args[1].lower() in Constants.PRIORITY_LEVELS:
                priority = args[1].lower()
            else:
                description = args[1]
                
                # Check if there's a priority in the third part
                if len(args) > 2 and args[2].lower() in Constants.PRIORITY_LEVELS:
                    priority = args[2].lower()
        
        # Create a new task
        task_id = generate_id()
        task = Task(
            id=task_id,
            title=title,
            description=description,
            priority=TaskPriority(priority)
        )
        
        # Add the task to the service
        created_task = self.task_service.create_task(task)
        print(f"Task added: {created_task.title} (ID: {created_task.id})")
    
    def do_list(self, arg: str):
        """
        List all tasks or filter by status/priority.
        Usage: list [status|priority]
        Example: list, list completed, list high
        """
        tasks = self.task_service.get_all_tasks()
        
        if arg:
            # Filter by status
            if arg in Constants.STATUS_VALUES:
                tasks = self.task_service.filter_tasks_by_status(TaskStatus(arg))
            # Filter by priority
            elif arg in Constants.PRIORITY_LEVELS:
                tasks = self.task_service.filter_tasks_by_priority(arg)
            else:
                print(f"Unknown filter: {arg}. Use status or priority.")
                return
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"Found {len(tasks)} task(s):")
        for task in tasks:
            print(f"- [{task.id}] {task.title}")
            print(f"  Status: {task.status.value}, Priority: {task.priority.value}")
            if task.description:
                print(f"  Description: {task.description}")
            if task.due_date:
                print(f"  Due: {task.due_date}")
            if task.tags:
                print(f"  Tags: {', '.join(task.tags)}")
            print()
    
    def do_complete(self, arg: str):
        """
        Mark a task as completed.
        Usage: complete <task_id>
        Example: complete abc123
        """
        if not arg:
            print("Usage: complete <task_id>")
            return
        
        task = self.task_service.mark_task_completed(arg)
        if task:
            print(f"Task '{task.title}' marked as completed.")
        else:
            print(f"Task with ID '{arg}' not found.")
    
    def do_delete(self, arg: str):
        """
        Delete a task.
        Usage: delete <task_id>
        Example: delete abc123
        """
        if not arg:
            print("Usage: delete <task_id>")
            return
        
        success = self.task_service.delete_task(arg)
        if success:
            print(f"Task with ID '{arg}' deleted.")
        else:
            print(f"Task with ID '{arg}' not found.")
    
    def do_update(self, arg: str):
        """
        Update a task.
        Usage: update <task_id> <field> <value>
        Example: update abc123 title "Updated title"
        Supported fields: title, description, priority, status
        """
        args = arg.split(None, 2)
        if len(args) < 3:
            print("Usage: update <task_id> <field> <value>")
            return
        
        task_id, field, value = args
        
        # Get the existing task
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Task with ID '{task_id}' not found.")
            return
        
        # Update the specified field
        if field == "title":
            task.title = value
        elif field == "description":
            task.description = value
        elif field == "priority":
            if value in Constants.PRIORITY_LEVELS:
                task.priority = TaskPriority(value)
            else:
                print(f"Invalid priority. Use one of: {', '.join(Constants.PRIORITY_LEVELS)}")
                return
        elif field == "status":
            if value in Constants.STATUS_VALUES:
                if value == "pending":
                    task.mark_pending()
                elif value == "in-progress":
                    task.mark_in_progress()
                elif value == "completed":
                    task.mark_completed()
            else:
                print(f"Invalid status. Use one of: {', '.join(Constants.STATUS_VALUES)}")
                return
        else:
            print(f"Invalid field. Use one of: title, description, priority, status")
            return
        
        # Update the task in the service
        updated_task = self.task_service.update_task(task_id, task)
        print(f"Task '{updated_task.title}' updated.")
    
    def do_search(self, arg: str):
        """
        Search tasks by title or description.
        Usage: search <query>
        Example: search groceries
        """
        if not arg:
            print("Usage: search <query>")
            return
        
        tasks = self.task_service.search_tasks(arg)
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"Found {len(tasks)} task(s) matching '{arg}':")
        for task in tasks:
            print(f"- [{task.id}] {task.title}")
            print(f"  Status: {task.status.value}, Priority: {task.priority.value}")
            if task.description:
                print(f"  Description: {task.description}")
            print()
    
    def do_sort(self, arg: str):
        """
        Sort tasks by due date, priority, or creation date.
        Usage: sort <by> [ascending|descending]
        Example: sort priority descending
        Supported sort by: due_date, priority, created_date
        """
        args = arg.split()
        if not args:
            print("Usage: sort <by> [ascending|descending]")
            print("Supported sort by: due_date, priority, created_date")
            return
        
        sort_by = args[0]
        ascending = True
        if len(args) > 1:
            ascending = args[1].lower() != "descending"
        
        if sort_by == "due_date":
            tasks = self.task_service.sort_tasks_by_due_date(ascending)
        elif sort_by == "priority":
            tasks = self.task_service.sort_tasks_by_priority(ascending)
        elif sort_by == "created_date":
            tasks = self.task_service.sort_tasks_by_created_date(ascending)
        else:
            print(f"Invalid sort option. Use one of: due_date, priority, created_date")
            return
        
        print(f"Tasks sorted by {sort_by} ({'ascending' if ascending else 'descending'}):")
        for task in tasks:
            print(f"- [{task.id}] {task.title}")
            print(f"  Status: {task.status.value}, Priority: {task.priority.value}")
            if task.due_date:
                print(f"  Due: {task.due_date}")
            print()
    
    def do_quit(self, arg: str):
        """
        Quit the CLI.
        Usage: quit
        """
        print("Goodbye!")
        return True
    
    def do_exit(self, arg: str):
        """
        Exit the CLI.
        Usage: exit
        """
        return self.do_quit(arg)
    
    def do_EOF(self, arg: str):
        """Handle EOF (Ctrl+D) to exit."""
        print()
        return self.do_quit(arg)


def run_cli():
    """Run the CLI interface."""
    TodoCLI().cmdloop()