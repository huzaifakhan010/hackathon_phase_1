"""
Basic logging configuration for the Evolution of Todo application.

This module sets up the basic logging configuration for the application.
"""
import logging
import os
from src.config import Config


def setup_logging():
    """Set up basic logging configuration."""
    # Create logs directory if it doesn't exist
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL.upper()),
        format=Config.LOG_FORMAT,
        handlers=[
            logging.FileHandler('logs/app.log'),
            logging.StreamHandler()  # Also log to console
        ]
    )
    
    # Get the logger for this app
    logger = logging.getLogger('evolution-of-todo')
    logger.info("Logging configured successfully")


# Call setup_logging when this module is imported
setup_logging()