"""
TodoList model representing a collection of Task entities with operations to manage them.
"""
from .task import Task


class TodoList:
    """
    Collection of Task entities with operations to manage them.

    Attributes:
        tasks (list): Internal storage of Task objects, maintained in order of addition
        _next_id (int): The next ID to assign to a new task
    """

    def __init__(self):
        """
        Initialize an empty TodoList.
        """
        self.tasks = []
        self._next_id = 1

    def add_task(self, title, description="", priority="medium", tags=None):
        """
        Creates a new Task with auto-generated ID and adds to the list.

        Args:
            title (str): Required title of the task
            description (str, optional): Optional description of the task. Defaults to "".
            priority (str, optional): Priority level of the task. Defaults to "medium".
            tags (list, optional): List of tags associated with the task. Defaults to None.

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If title is empty or priority is invalid or tags are invalid
        """
        new_task = Task(
            id=str(self._next_id), 
            title=title, 
            description=description, 
            priority=priority, 
            tags=tags or []
        )
        self.tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_all_tasks(self):
        """
        Returns all tasks in the list.

        Returns:
            list: List of all Task objects in the TodoList
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id):
        """
        Returns the task with the specified ID or None if not found.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The Task object with the specified ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, new_title=None, new_description=None, new_priority=None, new_tags=None):
        """
        Updates the specified task's title, description, priority, and/or tags.

        Args:
            task_id (int): The ID of the task to update
            new_title (str, optional): New title for the task. Defaults to None.
            new_description (str, optional): New description for the task. Defaults to None.
            new_priority (str, optional): New priority for the task. Defaults to None.
            new_tags (list, optional): New tags for the task. Defaults to None.

        Returns:
            bool: True if the task was found and updated, False otherwise

        Raises:
            ValueError: If new_title is provided but is empty, or priority/tags are invalid
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(new_title, new_description, new_priority, new_tags)
            return True
        return False

    def mark_complete(self, task_id):
        """
        Sets the completed status of the specified task to True.

        Args:
            task_id (int): The ID of the task to mark as complete

        Returns:
            bool: True if the task was found and marked complete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_completed()
            return True
        return False

    def mark_incomplete(self, task_id):
        """
        Sets the completed status of the specified task to False.

        Args:
            task_id (int): The ID of the task to mark as incomplete

        Returns:
            bool: True if the task was found and marked incomplete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            # Mark as incomplete, forcing the transition if the task was completed
            original_status = task.status
            task.mark_pending(force=True)
            # Return True if the task status changed or if it was already not completed
            # If it was completed and is now pending, return True
            # If it was already not completed, return True
            # Only return False if the task wasn't found
            return True
        return False

    def delete_task(self, task_id):
        """
        Removes the specified task from the list.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def get_next_id(self):
        """
        Gets the next ID that will be assigned to a new task.

        Returns:
            int: The next available task ID
        """
        return self._next_id

    def search_tasks(self, keyword):
        """
        Returns tasks that contain the keyword in their title or description.

        Args:
            keyword (str): The keyword to search for

        Returns:
            list: List of Task objects that match the search criteria
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self.tasks:
            if (keyword_lower in task.title.lower()) or (keyword_lower in task.description.lower()):
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, priority=None, tags=None, completed=None):
        """
        Returns tasks that match the specified filter criteria.

        Args:
            priority (str, optional): Priority level to filter by. Defaults to None.
            tags (list, optional): List of tags to filter by. Task must have at least one of these tags. Defaults to None.
            completed (bool, optional): Completion status to filter by. Defaults to None.

        Returns:
            list: List of Task objects that match the filter criteria
        """
        filtered_tasks = []

        for task in self.tasks:
            # Check priority filter
            if priority is not None and task.priority.value != priority.lower():
                continue

            # Check tags filter
            if tags is not None and not any(tag in task.tags for tag in tags):
                continue

            # Check completed filter
            if completed is not None:
                if completed and task.status != "completed":
                    continue
                elif not completed and task.status == "completed":
                    continue

            filtered_tasks.append(task)

        return filtered_tasks

    def sort_tasks(self, sort_by="priority", ascending=True):
        """
        Returns tasks sorted by the specified attribute.

        Args:
            sort_by (str, optional): Attribute to sort by. Options: 'priority', 'title', 'completed'. Defaults to "priority".
            ascending (bool, optional): Sort order. True for ascending, False for descending. Defaults to True.

        Returns:
            list: List of Task objects sorted by the specified attribute
        """
        if sort_by == "priority":
            # Define priority order: low, medium, high, urgent
            priority_order = {"low": 0, "medium": 1, "high": 2, "urgent": 3}
            sorted_tasks = sorted(
                self.tasks,
                key=lambda task: priority_order.get(task.priority.value, -1),
                reverse=not ascending  # Standard reverse behavior
            )
        elif sort_by == "title":
            sorted_tasks = sorted(
                self.tasks,
                key=lambda task: task.title.lower(),
                reverse=not ascending
            )
        elif sort_by == "completed":
            # Sort by whether the task is completed (status == "completed")
            sorted_tasks = sorted(
                self.tasks,
                key=lambda task: task.status.value == "completed",  # False (not completed) sorts before True (completed)
                reverse=not ascending
            )
        else:
            # Default to priority if sort_by is not recognized
            priority_order = {"low": 0, "medium": 1, "high": 2, "urgent": 3}
            sorted_tasks = sorted(
                self.tasks,
                key=lambda task: priority_order.get(task.priority.value, -1),
                reverse=not ascending
            )

        return sorted_tasks