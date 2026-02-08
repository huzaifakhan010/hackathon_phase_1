"""
Main entry point for the Evolution of Todo application.

This module serves as the main entry point for the application.
"""
import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli.numbered_menu_interface import run_numbered_menu_cli
from config import Config


def main():
    """
    Main function to run the Evolution of Todo application.

    This function serves as the entry point for the application.
    It checks the execution environment and runs the appropriate interface.
    """
    print(f"Starting {Config.APP_NAME} v{Config.APP_VERSION}")

    # Check if we're running in CLI mode
    if len(sys.argv) == 1:
        # No arguments provided, run the CLI interface
        print("Running in CLI mode...")
        run_numbered_menu_cli()
    else:
        # Arguments provided, could be for different modes in future phases
        command = sys.argv[1]
        if command == "--cli":
            run_numbered_menu_cli()
        elif command == "--version":
            print(f"{Config.APP_NAME} v{Config.APP_VERSION}")
        elif command == "--help":
            print_help()
        else:
            print(f"Unknown command: {command}")
            print_help()
            sys.exit(1)


def print_help():
    """Print help information for the application."""
    print("\nEvolution of Todo - Command Line Interface")
    print("=" * 40)
    print("Usage: python -m src.main [options]")
    print()
    print("Options:")
    print("  --cli      Run the command-line interface (default)")
    print("  --version  Show application version")
    print("  --help     Show this help message")
    print()
    print("In CLI mode, the following commands are available:")
    print("  1. Add Task")
    print("  2. View All Tasks")
    print("  3. Update Task")
    print("  4. Mark Task Complete")
    print("  5. Delete Task")
    print("  6. Search Tasks")
    print("  7. Filter Tasks")
    print("  8. Sort Tasks")
    print("  9. Exit")
    print()


if __name__ == "__main__":
    main()