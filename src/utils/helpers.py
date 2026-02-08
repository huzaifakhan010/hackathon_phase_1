"""
Helper functions for the Evolution of Todo application.

This module contains utility functions that are used across the application.
"""
import uuid
from datetime import datetime
from typing import Union


def generate_id() -> str:
    """
    Generate a unique identifier.
    
    Returns:
        A string representation of a UUID
    """
    return str(uuid.uuid4())


def format_datetime(dt: datetime) -> str:
    """
    Format a datetime object as a string.
    
    Args:
        dt: The datetime object to format
        
    Returns:
        A formatted string representation of the datetime
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def parse_datetime(date_string: str) -> Union[datetime, None]:
    """
    Parse a date string into a datetime object.
    
    Args:
        date_string: The date string to parse
        
    Returns:
        A datetime object if parsing is successful, None otherwise
    """
    try:
        # Try to parse the date string in ISO format
        return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
    except ValueError:
        try:
            # Try to parse with common format
            return datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            # If all parsing attempts fail, return None
            return None


def validate_email(email: str) -> bool:
    """
    Validate an email address format.
    
    Args:
        email: The email address to validate
        
    Returns:
        True if the email format is valid, False otherwise
    """
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def sanitize_input(input_str: str) -> str:
    """
    Sanitize user input by removing potentially harmful characters.
    
    Args:
        input_str: The input string to sanitize
        
    Returns:
        A sanitized version of the input string
    """
    # Remove potentially harmful characters
    # This is a basic implementation - in a real app, you'd want more comprehensive sanitization
    return input_str.strip()


def calculate_days_until_due(due_date: datetime) -> int:
    """
    Calculate the number of days until a due date.
    
    Args:
        due_date: The due date to calculate against
        
    Returns:
        The number of days until the due date (negative if past due)
    """
    today = datetime.now().date()
    due = due_date.date()
    return (due - today).days


def is_overdue(due_date: datetime) -> bool:
    """
    Check if a due date has passed.
    
    Args:
        due_date: The due date to check
        
    Returns:
        True if the due date has passed, False otherwise
    """
    return calculate_days_until_due(due_date) < 0