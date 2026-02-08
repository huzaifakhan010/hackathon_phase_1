"""
RecurrenceRule model for the Evolution of Todo application.

This module defines the RecurrenceRule entity with all required fields and validation rules
as specified in the data model.
"""
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class RecurrencePattern(str, Enum):
    """Enumeration of possible recurrence patterns."""
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class RecurrenceRule(BaseModel):
    """
    Represents a recurrence rule for recurring tasks.
    
    Attributes:
        id: Unique identifier for the recurrence rule
        pattern: The recurrence pattern (daily, weekly, monthly, yearly)
        interval: Frequency multiplier (e.g., every 2 weeks)
        start_date: When the recurrence begins
        end_date: Optional end date for the recurrence
        days_of_week: Days of the week for weekly patterns (0=Monday, 6=Sunday)
        days_of_month: Days of the month for monthly patterns (1-31)
    """
    
    id: str
    pattern: RecurrencePattern
    interval: int = Field(..., gt=0)  # Must be a positive integer
    start_date: datetime
    end_date: Optional[datetime] = None
    days_of_week: List[int] = []  # For weekly patterns (0=Monday, 6=Sunday)
    days_of_month: List[int] = []  # For monthly patterns (1-31)
    
    @field_validator('interval')
    def validate_interval(cls, v):
        """Validate that interval is a positive integer."""
        if v <= 0:
            raise ValueError('Interval must be a positive integer')
        return v
    
    @field_validator('end_date')
    def validate_end_date(cls, v, values):
        """Validate that end date is after start date if provided."""
        if v and 'start_date' in values.data and v < values.data['start_date']:
            raise ValueError('End date must be after start date')
        return v
    
    @field_validator('days_of_week')
    def validate_days_of_week(cls, v):
        """Validate that days of week are in the range 0-6."""
        for day in v:
            if day < 0 or day > 6:
                raise ValueError('Days of week must be in the range 0-6 (0=Monday, 6=Sunday)')
        return v
    
    @field_validator('days_of_month')
    def validate_days_of_month(cls, v):
        """Validate that days of month are in the range 1-31."""
        for day in v:
            if day < 1 or day > 31:
                raise ValueError('Days of month must be in the range 1-31')
        return v