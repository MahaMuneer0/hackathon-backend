#!/usr/bin/env python3
"""
Test script to verify database initialization
"""

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.database import create_db_and_tables, get_session
from app.models.user import UserCreate
from app.database.crud import create_user, get_user_by_email


def test_database():
    print("Testing database initialization...")

    create_db_and_tables()
    print("✓ Database tables created")

    print("\nTesting user creation...")

    session_generator = get_session()
    session = next(session_generator)

    try:
        # Clean up if user already exists
        existing_user = get_user_by_email(session, "test@example.com")
        if existing_user:
            session.delete(existing_user)
            session.commit()

        user_data = UserCreate(
            email="test@example.com",
            username="testuser",
            first_name="Test",
            last_name="User",
            password="secure123"
        )

        created_user = create_user(session, user_data)
        print(f"✓ User created with ID: {created_user.id}")

        retrieved_user = get_user_by_email(session, "test@example.com")
        if retrieved_user:
            print(f"✓ User retrieved successfully: {retrieved_user.username}")
        else:
            print("✗ Failed to retrieve user")
            return False

    finally:
        session.close()

    print("\n✓ All database tests passed!")
    return True


if __name__ == "__main__":
    if not test_database():
        sys.exit(1)
