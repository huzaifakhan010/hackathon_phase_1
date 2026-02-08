"""
Constants module for the Evolution of Todo application.

This module contains application-wide constant values.
"""


class Constants:
    """Application constants class."""
    
    # Task-related constants
    TASK_TITLE_MAX_LENGTH = 200
    TASK_TITLE_MIN_LENGTH = 1
    TASK_DESCRIPTION_MAX_LENGTH = 10000
    
    # User-related constants
    USER_NAME_MAX_LENGTH = 100
    USER_NAME_MIN_LENGTH = 1
    
    # Tag-related constants
    TAG_MAX_LENGTH = 50
    TAG_MIN_LENGTH = 1
    MAX_TAGS_PER_TASK = 10
    
    # Priority levels
    PRIORITY_LOW = "low"
    PRIORITY_MEDIUM = "medium"
    PRIORITY_HIGH = "high"
    PRIORITY_URGENT = "urgent"
    PRIORITY_LEVELS = [PRIORITY_LOW, PRIORITY_MEDIUM, PRIORITY_HIGH, PRIORITY_URGENT]
    
    # Status values
    STATUS_PENDING = "pending"
    STATUS_IN_PROGRESS = "in-progress"
    STATUS_COMPLETED = "completed"
    STATUS_VALUES = [STATUS_PENDING, STATUS_IN_PROGRESS, STATUS_COMPLETED]
    
    # Recurrence patterns
    RECURRENCE_DAILY = "daily"
    RECURRENCE_WEEKLY = "weekly"
    RECURRENCE_MONTHLY = "monthly"
    RECURRENCE_YEARLY = "yearly"
    RECURRENCE_PATTERNS = [RECURRENCE_DAILY, RECURRENCE_WEEKLY, RECURRENCE_MONTHLY, RECURRENCE_YEARLY]
    
    # Default values
    DEFAULT_PRIORITY = PRIORITY_MEDIUM
    DEFAULT_STATUS = STATUS_PENDING
    
    # API-related constants
    API_VERSION = "v1"
    API_PREFIX = f"/api/{API_VERSION}"
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100
    
    # Error messages
    ERROR_INVALID_TITLE = "Title must be between 1 and 200 characters"
    ERROR_INVALID_EMAIL = "Invalid email format"
    ERROR_INVALID_PRIORITY = f"Priority must be one of: {', '.join(PRIORITY_LEVELS)}"
    ERROR_INVALID_STATUS = f"Status must be one of: {', '.join(STATUS_VALUES)}"
    ERROR_INVALID_RECURRENCE_PATTERN = f"Recurrence pattern must be one of: {', '.join(RECURRENCE_PATTERNS)}"
    
    # Validation patterns
    EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # File-related constants
    MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB
    ALLOWED_FILE_EXTENSIONS = ['.txt', '.pdf', '.doc', '.docx', '.jpg', '.jpeg', '.png']
    
    # Notification settings
    NOTIFICATION_METHOD_EMAIL = "email"
    NOTIFICATION_METHOD_PUSH = "push"
    NOTIFICATION_METHOD_SMS = "sms"
    NOTIFICATION_METHODS = [NOTIFICATION_METHOD_EMAIL, NOTIFICATION_METHOD_PUSH, NOTIFICATION_METHOD_SMS]
    
    # Language codes
    LANGUAGE_ENGLISH = "en"
    LANGUAGE_URDU = "ur"
    SUPPORTED_LANGUAGES = [LANGUAGE_ENGLISH, LANGUAGE_URDU]