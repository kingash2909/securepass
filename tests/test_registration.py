#!/usr/bin/env python3
"""
Test script to verify registration functionality
"""

import os
import sys
import hashlib
import secrets

# Add the webapp directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'webapp'))

# Import the encryption helper
from webapp.encryption_helper import PasswordEncryption

# Import database functions
from webapp.database import init_db, create_user, get_user_by_username, get_user_by_email

def test_registration():
    """Test user registration functionality"""
    print("Testing registration functionality...")
    
    # Initialize database
    init_db()
    print("✓ Database initialized")
    
    # Create encryption helper
    encryptor = PasswordEncryption()
    
    # Test data
    username = "testuser"
    email = "test@example.com"
    password = "testpassword123"
    
    # Hash the password
    password_hash = encryptor.hash_master_password(password)
    print(f"✓ Password hashed: {type(password_hash)}")
    print(f"  Hash content: {password_hash[:50]}...")
    
    # Create user
    try:
        user_id = create_user(username, email, password_hash)
        print(f"✓ User created with ID: {user_id}")
    except Exception as e:
        print(f"✗ Failed to create user: {e}")
        return False
    
    # Retrieve user
    user = get_user_by_username(username)
    if user:
        print("✓ User retrieved by username")
        print(f"  Username: {user['username']}")
        print(f"  Email: {user['email']}")
        print(f"  Password hash: {user['password_hash'][:50]}...")
    else:
        print("✗ Failed to retrieve user by username")
        return False
    
    # Verify password
    try:
        is_valid = encryptor.verify_master_password(password, user['password_hash'])
        if is_valid:
            print("✓ Password verification successful")
        else:
            print("✗ Password verification failed")
            return False
    except Exception as e:
        print(f"✗ Password verification error: {e}")
        return False
    
    print("\n🎉 Registration test passed!")
    return True

if __name__ == "__main__":
    test_registration()