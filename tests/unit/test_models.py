"""
Unit tests for the models in the Evolution of Todo application.

This module contains unit tests for the Task, User, and RecurrenceRule models.
"""
import pytest
from datetime import datetime, timedelta
from src.models.task import Task, TaskStatus, TaskPriority
from src.models.user import User
from src.models.recurrence_rule import RecurrenceRule, RecurrencePattern
from src.utils.helpers import generate_id


class TestTaskModel:
    """Test cases for the Task model."""
    
    def test_task_creation_with_required_fields(self):
        """Test creating a task with only required fields."""
        task_id = generate_id()
        task = Task(id=task_id, title="Test Task")
        
        assert task.id == task_id
        assert task.title == "Test Task"
        assert task.status == TaskStatus.PENDING
        assert task.priority == TaskPriority.MEDIUM
        assert task.created_at is not None
        assert task.updated_at is not None
    
    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields."""
        task_id = generate_id()
        now = datetime.now()
        task = Task(
            id=task_id,
            title="Test Task",
            description="Test Description",
            status=TaskStatus.IN_PROGRESS,
            priority=TaskPriority.HIGH,
            tags=["work", "important"],
            due_date=now + timedelta(days=1),
            recurrence_pattern="daily"
        )
        
        assert task.id == task_id
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == TaskStatus.IN_PROGRESS
        assert task.priority == TaskPriority.HIGH
        assert "work" in task.tags
        assert "important" in task.tags
        assert task.due_date is not None
        assert task.recurrence_pattern == "daily"
    
    def test_task_title_validation_min_length(self):
        """Test that task title must be at least 1 character."""
        with pytest.raises(ValueError):
            Task(id=generate_id(), title="")
    
    def test_task_title_validation_max_length(self):
        """Test that task title must be at most 200 characters."""
        with pytest.raises(ValueError):
            Task(id=generate_id(), title="x" * 201)
    
    def test_task_due_date_validation_past(self):
        """Test that due date must be in the future."""
        past_date = datetime.now() - timedelta(days=1)
        with pytest.raises(ValueError):
            Task(id=generate_id(), title="Test Task", due_date=past_date)
    
    def test_mark_completed(self):
        """Test marking a task as completed."""
        task = Task(id=generate_id(), title="Test Task")
        original_updated_at = task.updated_at
        
        task.mark_completed()
        
        assert task.status == TaskStatus.COMPLETED
        assert task.completed_at is not None
        assert task.updated_at > original_updated_at
    
    def test_mark_in_progress_from_pending(self):
        """Test marking a pending task as in-progress."""
        task = Task(id=generate_id(), title="Test Task", status=TaskStatus.PENDING)
        original_updated_at = task.updated_at
        
        task.mark_in_progress()
        
        assert task.status == TaskStatus.IN_PROGRESS
        assert task.updated_at > original_updated_at
    
    def test_mark_in_progress_from_completed_fails(self):
        """Test that marking a completed task as in-progress doesn't change status."""
        task = Task(id=generate_id(), title="Test Task", status=TaskStatus.COMPLETED)
        original_status = task.status
        original_updated_at = task.updated_at
        
        task.mark_in_progress()
        
        assert task.status == original_status
        assert task.updated_at == original_updated_at
    
    def test_mark_pending_from_in_progress(self):
        """Test marking an in-progress task as pending."""
        task = Task(id=generate_id(), title="Test Task", status=TaskStatus.IN_PROGRESS)
        original_updated_at = task.updated_at
        
        task.mark_pending()
        
        assert task.status == TaskStatus.PENDING
        assert task.updated_at > original_updated_at
    
    def test_mark_pending_from_completed_fails(self):
        """Test that marking a completed task as pending doesn't change status."""
        task = Task(id=generate_id(), title="Test Task", status=TaskStatus.COMPLETED)
        original_status = task.status
        original_updated_at = task.updated_at
        
        task.mark_pending()
        
        assert task.status == original_status
        assert task.updated_at == original_updated_at


class TestUserModel:
    """Test cases for the User model."""
    
    def test_user_creation_with_required_fields(self):
        """Test creating a user with required fields."""
        user_id = generate_id()
        user = User(id=user_id, email="test@example.com", name="Test User")
        
        assert user.id == user_id
        assert user.email == "test@example.com"
        assert user.name == "Test User"
        assert user.created_at is not None
    
    def test_user_name_validation_min_length(self):
        """Test that user name must be at least 1 character."""
        with pytest.raises(ValueError):
            User(id=generate_id(), email="test@example.com", name="")
    
    def test_user_name_validation_max_length(self):
        """Test that user name must be at most 100 characters."""
        with pytest.raises(ValueError):
            User(id=generate_id(), email="test@example.com", name="x" * 101)
    
    def test_user_email_validation(self):
        """Test that user email must be valid."""
        with pytest.raises(ValueError):
            User(id=generate_id(), email="invalid-email", name="Test User")


class TestRecurrenceRuleModel:
    """Test cases for the RecurrenceRule model."""
    
    def test_recurrence_rule_creation(self):
        """Test creating a recurrence rule with required fields."""
        rule_id = generate_id()
        start_date = datetime.now()
        rule = RecurrenceRule(
            id=rule_id,
            pattern=RecurrencePattern.WEEKLY,
            interval=1,
            start_date=start_date
        )
        
        assert rule.id == rule_id
        assert rule.pattern == RecurrencePattern.WEEKLY
        assert rule.interval == 1
        assert rule.start_date == start_date
    
    def test_recurrence_rule_interval_validation(self):
        """Test that interval must be positive."""
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.DAILY,
                interval=0,
                start_date=datetime.now()
            )
        
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.DAILY,
                interval=-1,
                start_date=datetime.now()
            )
    
    def test_recurrence_rule_end_date_validation(self):
        """Test that end date must be after start date."""
        start_date = datetime.now()
        end_date = start_date - timedelta(days=1)
        
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.WEEKLY,
                interval=1,
                start_date=start_date,
                end_date=end_date
            )
    
    def test_recurrence_rule_days_of_week_validation(self):
        """Test that days of week must be in range 0-6."""
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.WEEKLY,
                interval=1,
                start_date=datetime.now(),
                days_of_week=[7]  # Invalid day
            )
        
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.WEEKLY,
                interval=1,
                start_date=datetime.now(),
                days_of_week=[-1]  # Invalid day
            )
    
    def test_recurrence_rule_days_of_month_validation(self):
        """Test that days of month must be in range 1-31."""
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.MONTHLY,
                interval=1,
                start_date=datetime.now(),
                days_of_month=[0]  # Invalid day
            )
        
        with pytest.raises(ValueError):
            RecurrenceRule(
                id=generate_id(),
                pattern=RecurrencePattern.MONTHLY,
                interval=1,
                start_date=datetime.now(),
                days_of_month=[32]  # Invalid day
            )