"""
Configuration module for the Evolution of Todo application.

This module contains application-wide configuration settings.
"""
import os
from typing import Optional


class Config:
    """Application configuration class."""
    
    # Application settings
    APP_NAME = "Evolution of Todo"
    APP_VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # Database settings (for later phases)
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")
    DATABASE_POOL_SIZE = int(os.getenv("DATABASE_POOL_SIZE", "5"))
    
    # API settings
    API_V1_STR = "/api/v1"
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # File upload settings
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", "16777216"))  # 16MB
    
    # Logging settings
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = os.getenv("LOG_FORMAT", "%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    
    # Feature flags
    ENABLE_RECURRING_TASKS = os.getenv("ENABLE_RECURRING_TASKS", "True").lower() == "true"
    ENABLE_DUE_DATE_REMINDERS = os.getenv("ENABLE_DUE_DATE_REMINDERS", "True").lower() == "true"
    ENABLE_PRIORITY_TAGS = os.getenv("ENABLE_PRIORITY_TAGS", "True").lower() == "true"
    
    # Internationalization
    DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")
    SUPPORTED_LANGUAGES = os.getenv("SUPPORTED_LANGUAGES", "en,ur").split(",")
    
    @classmethod
    def get_database_url(cls) -> str:
        """Get the database URL, with fallback to default."""
        return cls.DATABASE_URL
    
    @classmethod
    def get_secret_key(cls) -> str:
        """Get the secret key, with warning if using default."""
        if cls.SECRET_KEY == "dev-secret-key-change-in-production":
            print("WARNING: Using default secret key. Change for production!")
        return cls.SECRET_KEY
    
    @classmethod
    def is_production(cls) -> bool:
        """Check if running in production environment."""
        env = os.getenv("ENVIRONMENT", "development").lower()
        return env == "production"