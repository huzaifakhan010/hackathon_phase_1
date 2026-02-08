"""
Unit tests for the TaskService functionality in the Evolution of Todo application.

This module contains comprehensive tests for the TaskService class.
"""
import pytest
from datetime import datetime, timedelta
from src.services.task_service import TaskService
from src.models.task import Task, TaskStatus, TaskPriority
from src.models.recurrence_rule import RecurrenceRule, RecurrencePattern
from src.utils.helpers import generate_id


class TestTaskServiceComprehensive:
    """Comprehensive test cases for the TaskService."""
    
    def setup_method(self):
        """Set up a fresh TaskService for each test."""
        self.service = TaskService()
    
    def test_process_recurring_tasks_creates_new_instances(self):
        """Test that processing recurring tasks creates new instances."""
        # Create a completed recurring task
        task_id = generate_id()
        task = Task(
            id=task_id,
            title="Weekly Meeting",
            status=TaskStatus.COMPLETED,
            recurrence_pattern="weekly"
        )
        self.service.create_task(task)
        
        # Initially, there should be 1 task
        assert len(self.service.get_all_tasks()) == 1
        
        # Process recurring tasks
        self.service.process_recurring_tasks()
        
        # After processing, there should be 2 tasks (original + new occurrence)
        all_tasks = self.service.get_all_tasks()
        assert len(all_tasks) == 2
        
        # Verify that one task is completed and one is pending
        completed_tasks = self.service.filter_tasks_by_status(TaskStatus.COMPLETED)
        pending_tasks = self.service.filter_tasks_by_status(TaskStatus.PENDING)
        
        assert len(completed_tasks) == 1
        assert len(pending_tasks) == 1
    
    def test_process_recurring_tasks_only_processes_completed_tasks(self):
        """Test that only completed tasks with recurrence patterns are processed."""
        # Create a completed recurring task
        completed_task = Task(
            id=generate_id(),
            title="Completed Recurring Task",
            status=TaskStatus.COMPLETED,
            recurrence_pattern="daily"
        )
        
        # Create a pending recurring task
        pending_task = Task(
            id=generate_id(),
            title="Pending Recurring Task",
            status=TaskStatus.PENDING,
            recurrence_pattern="daily"
        )
        
        # Create a completed non-recurring task
        completed_non_recurring = Task(
            id=generate_id(),
            title="Completed Non-Recurring Task",
            status=TaskStatus.COMPLETED
        )
        
        self.service.create_task(completed_task)
        self.service.create_task(pending_task)
        self.service.create_task(completed_non_recurring)
        
        # Initially, there should be 3 tasks
        assert len(self.service.get_all_tasks()) == 3
        
        # Process recurring tasks
        self.service.process_recurring_tasks()
        
        # After processing, there should be 4 tasks (original completed recurring + new occurrence + others unchanged)
        all_tasks = self.service.get_all_tasks()
        assert len(all_tasks) == 4
    
    def test_create_task_sets_timestamps(self):
        """Test that creating a task sets the appropriate timestamps."""
        before_creation = datetime.now()
        task_id = generate_id()
        task = Task(id=task_id, title="Test Task")
        
        created_task = self.service.create_task(task)
        after_creation = datetime.now()
        
        # Check that timestamps are set appropriately
        assert created_task.created_at >= before_creation
        assert created_task.created_at <= after_creation
        assert created_task.updated_at >= before_creation
        assert created_task.updated_at <= after_creation
    
    def test_update_task_updates_timestamp(self):
        """Test that updating a task updates the timestamp."""
        task_id = generate_id()
        original_task = Task(id=task_id, title="Original Task")
        self.service.create_task(original_task)
        
        original_updated_at = self.service.get_task(task_id).updated_at
        
        # Wait a moment to ensure different timestamp
        import time
        time.sleep(0.01)
        
        updated_task = Task(id=task_id, title="Updated Task")
        self.service.update_task(task_id, updated_task)
        
        updated_task_from_service = self.service.get_task(task_id)
        assert updated_task_from_service.updated_at > original_updated_at
    
    def test_mark_task_completed_sets_completion_time(self):
        """Test that marking a task completed sets the completion time."""
        task_id = generate_id()
        task = Task(id=task_id, title="Test Task")
        self.service.create_task(task)
        
        before_completion = datetime.now()
        self.service.mark_task_completed(task_id)
        after_completion = datetime.now()
        
        completed_task = self.service.get_task(task_id)
        assert completed_task.status == TaskStatus.COMPLETED
        assert completed_task.completed_at >= before_completion
        assert completed_task.completed_at <= after_completion
    
    def test_filter_tasks_by_multiple_criteria(self):
        """Test filtering tasks by multiple criteria."""
        # Create tasks with different properties
        task1 = Task(id=generate_id(), title="High Priority Pending", priority=TaskPriority.HIGH, status=TaskStatus.PENDING)
        task2 = Task(id=generate_id(), title="High Priority Completed", priority=TaskPriority.HIGH, status=TaskStatus.COMPLETED)
        task3 = Task(id=generate_id(), title="Low Priority Pending", priority=TaskPriority.LOW, status=TaskStatus.PENDING)
        
        self.service.create_task(task1)
        self.service.create_task(task2)
        self.service.create_task(task3)
        
        # Test filtering by high priority
        high_priority_tasks = self.service.filter_tasks_by_priority("high")
        assert len(high_priority_tasks) == 2
        task_titles = [t.title for t in high_priority_tasks]
        assert "High Priority Pending" in task_titles
        assert "High Priority Completed" in task_titles
        
        # Test filtering by pending status
        pending_tasks = self.service.filter_tasks_by_status(TaskStatus.PENDING)
        assert len(pending_tasks) == 2
        task_titles = [t.title for t in pending_tasks]
        assert "High Priority Pending" in task_titles
        assert "Low Priority Pending" in task_titles
    
    def test_sort_tasks_by_priority_correct_order(self):
        """Test that sorting by priority gives the correct order."""
        # Create tasks with different priorities
        task_urgent = Task(id=generate_id(), title="Urgent Task", priority=TaskPriority.URGENT)
        task_high = Task(id=generate_id(), title="High Task", priority=TaskPriority.HIGH)
        task_medium = Task(id=generate_id(), title="Medium Task", priority=TaskPriority.MEDIUM)
        task_low = Task(id=generate_id(), title="Low Task", priority=TaskPriority.LOW)
        
        self.service.create_task(task_low)
        self.service.create_task(task_urgent)
        self.service.create_task(task_medium)
        self.service.create_task(task_high)
        
        # Sort by priority descending (highest first)
        sorted_tasks = self.service.sort_tasks_by_priority(ascending=False)
        
        # Check the order is urgent, high, medium, low
        priorities = [task.priority for task in sorted_tasks]
        expected_order = [TaskPriority.URGENT, TaskPriority.HIGH, TaskPriority.MEDIUM, TaskPriority.LOW]
        assert priorities == expected_order
        
        # Sort by priority ascending (lowest first)
        sorted_tasks_asc = self.service.sort_tasks_by_priority(ascending=True)
        
        # Check the order is low, medium, high, urgent
        priorities_asc = [task.priority for task in sorted_tasks_asc]
        expected_order_asc = [TaskPriority.LOW, TaskPriority.MEDIUM, TaskPriority.HIGH, TaskPriority.URGENT]
        assert priorities_asc == expected_order_asc
    
    def test_sort_tasks_by_due_date_correct_order(self):
        """Test that sorting by due date gives the correct order."""
        # Create tasks with different due dates
        future_date = datetime.now() + timedelta(days=5)
        past_date = datetime.now() - timedelta(days=5)
        far_future_date = datetime.now() + timedelta(days=10)
        
        task_past = Task(id=generate_id(), title="Past Due Task", due_date=past_date)
        task_future = Task(id=generate_id(), title="Future Task", due_date=future_date)
        task_far_future = Task(id=generate_id(), title="Far Future Task", due_date=far_future_date)
        task_no_due = Task(id=generate_id(), title="No Due Date Task")  # No due date
        
        self.service.create_task(task_past)
        self.service.create_task(task_future)
        self.service.create_task(task_far_future)
        self.service.create_task(task_no_due)
        
        # Sort by due date ascending (earliest first)
        sorted_tasks = self.service.sort_tasks_by_due_date(ascending=True)
        
        # Check the order is past, future, far future, no due date
        due_dates = [task.due_date for task in sorted_tasks]
        expected_order = [past_date, future_date, far_future_date, None]
        assert due_dates == expected_order
        
        # Sort by due date descending (latest first)
        sorted_tasks_desc = self.service.sort_tasks_by_due_date(ascending=False)
        
        # Check the order is far future, future, past, no due date
        due_dates_desc = [task.due_date for task in sorted_tasks_desc]
        expected_order_desc = [far_future_date, future_date, past_date, None]
        assert due_dates_desc == expected_order_desc
    
    def test_filter_tasks_by_tag_multiple_tags(self):
        """Test filtering tasks by tags when tasks have multiple tags."""
        # Create tasks with multiple tags
        task1 = Task(id=generate_id(), title="Work Task", tags=["work", "important", "meeting"])
        task2 = Task(id=generate_id(), title="Personal Task", tags=["personal", "health"])
        task3 = Task(id=generate_id(), title="Project Task", tags=["work", "project", "important"])
        
        self.service.create_task(task1)
        self.service.create_task(task2)
        self.service.create_task(task3)
        
        # Filter by 'work' tag
        work_tasks = self.service.filter_tasks_by_tag("work")
        assert len(work_tasks) == 2
        work_titles = {task.title for task in work_tasks}
        assert work_titles == {"Work Task", "Project Task"}
        
        # Filter by 'important' tag
        important_tasks = self.service.filter_tasks_by_tag("important")
        assert len(important_tasks) == 2
        important_titles = {task.title for task in important_tasks}
        assert important_titles == {"Work Task", "Project Task"}
        
        # Filter by 'health' tag
        health_tasks = self.service.filter_tasks_by_tag("health")
        assert len(health_tasks) == 1
        assert health_tasks[0].title == "Personal Task"
    
    def test_search_tasks_case_insensitive(self):
        """Test that searching tasks is case insensitive."""
        task1 = Task(id=generate_id(), title="MEETING with Team", description="Discuss project")
        task2 = Task(id=generate_id(), title="grocery shopping", description="BUY MILK")
        task3 = Task(id=generate_id(), title="Work task", description="finish Report")
        
        self.service.create_task(task1)
        self.service.create_task(task2)
        self.service.create_task(task3)
        
        # Search for "meeting" in various cases
        results1 = self.service.search_tasks("meeting")
        results2 = self.service.search_tasks("Meeting")
        results3 = self.service.search_tasks("MEETING")
        
        # All should return the same task
        assert len(results1) == 1
        assert len(results2) == 1
        assert len(results3) == 1
        assert results1[0].id == task1.id
        assert results2[0].id == task1.id
        assert results3[0].id == task1.id
        
        # Search in description
        desc_results = self.service.search_tasks("milk")
        assert len(desc_results) == 1
        assert desc_results[0].id == task2.id
    
    def test_create_recurrence_rule_validations(self):
        """Test creating recurrence rules with various validations."""
        rule_id = generate_id()
        start_date = datetime.now()
        
        # Valid rule
        valid_rule = RecurrenceRule(
            id=rule_id,
            pattern=RecurrencePattern.WEEKLY,
            interval=1,
            start_date=start_date
        )
        
        created_rule = self.service.create_recurrence_rule(valid_rule)
        assert created_rule.id == rule_id
        assert self.service.get_recurrence_rule(rule_id) is not None
        
        # Test that the rule was stored correctly
        retrieved_rule = self.service.get_recurrence_rule(rule_id)
        assert retrieved_rule.pattern == RecurrencePattern.WEEKLY
        assert retrieved_rule.interval == 1
        assert retrieved_rule.start_date == start_date