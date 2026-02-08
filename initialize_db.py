#!/usr/bin/env python3
"""
Database Initialization Script
Creates all database tables based on the defined models
"""

import sys
import os

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.database import create_db_and_tables


def initialize_database():
    """Initialize the database by creating all tables"""
    print("Initializing database...")
    try:
        create_db_and_tables()
        print("Database initialized successfully!")
        return True
    except Exception as e:
        print(f"Error initializing database: {str(e)}")
        return False


if __name__ == "__main__":
    success = initialize_database()
    if not success:
        sys.exit(1)