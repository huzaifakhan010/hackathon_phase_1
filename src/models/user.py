"""
User model for the Evolution of Todo application.

This module defines the User entity with all required fields and validation rules
as specified in the data model.
"""
from datetime import datetime
from typing import Dict, Optional
from pydantic import BaseModel, EmailStr, Field, field_validator
import re


class User(BaseModel):
    """
    Represents a user in the todo application.
    
    Attributes:
        id: Unique identifier for the user
        email: User's email address (unique, valid format)
        name: Display name for the user
        created_at: Timestamp when the user was created
        preferences: Dictionary of user settings
    """
    
    id: str
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=100)
    created_at: datetime = Field(default_factory=datetime.now)
    preferences: Optional[Dict[str, str]] = {}
    
    @field_validator('name')
    def validate_name(cls, v):
        """Validate that name is between 1-100 characters."""
        if len(v) < 1 or len(v) > 100:
            raise ValueError('Name must be between 1 and 100 characters')
        return v
    
    @field_validator('email')
    def validate_email_format(cls, v):
        """Validate that email has a valid format."""
        # EmailStr from Pydantic already validates format, but we can add additional checks
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', v):
            raise ValueError('Invalid email format')
        return v.lower()  # Normalize email to lowercase