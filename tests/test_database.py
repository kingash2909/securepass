#!/usr/bin/env python3
"""
Test script to verify database integration
"""

import os
import sys
import hashlib
import secrets
from datetime import datetime, timedelta

# Add the webapp directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'webapp'))

from webapp.database import (
    init_db, get_db_connection, create_user, get_user_by_username, get_user_by_email,
    add_password, get_passwords_by_user_id, create_reset_token, get_reset_token,
    create_recovery_key, get_recovery_key_by_user_id
)

def test_database_integration():
    """Test all database functions"""
    print("Testing database integration...")
    
    # Initialize database
    init_db()
    print("✓ Database initialized")
    
    # Test user creation
    username = "testuser"
    email = "test@example.com"
    password_hash = hashlib.sha256(b"testpassword").hexdigest()
    
    try:
        user_id = create_user(username, email, password_hash)
        print(f"✓ User created with ID: {user_id}")
    except Exception as e:
        print(f"✗ Failed to create user: {e}")
        return False
    
    # Test user retrieval
    user = get_user_by_username(username)
    if user and user['username'] == username:
        print("✓ User retrieved by username")
    else:
        print("✗ Failed to retrieve user by username")
        return False
    
    user = get_user_by_email(email)
    if user and user['email'] == email:
        print("✓ User retrieved by email")
    else:
        print("✗ Failed to retrieve user by email")
        return False
    
    # Test password storage
    site_name = "Test Site"
    site_url = "https://testsite.com"
    site_username = "testuser"
    encrypted_data = "encrypted_test_data"
    
    try:
        password_id = add_password(user_id, site_name, site_url, site_username, encrypted_data)
        print(f"✓ Password added with ID: {password_id}")
    except Exception as e:
        print(f"✗ Failed to add password: {e}")
        return False
    
    # Test password retrieval
    passwords = get_passwords_by_user_id(user_id)
    if passwords and len(passwords) > 0:
        print("✓ Passwords retrieved for user")
    else:
        print("✗ Failed to retrieve passwords for user")
        return False
    
    # Test reset token creation
    token = secrets.token_urlsafe(32)
    expiry = datetime.now() + timedelta(hours=1)
    
    try:
        token_id = create_reset_token(user_id, token, expiry)
        print(f"✓ Reset token created with ID: {token_id}")
    except Exception as e:
        print(f"✗ Failed to create reset token: {e}")
        return False
    
    # Test reset token retrieval
    token_data = get_reset_token(token)
    if token_data and token_data['token'] == token:
        print("✓ Reset token retrieved")
    else:
        print("✗ Failed to retrieve reset token")
        return False
    
    # Test recovery key creation
    recovery_hash = hashlib.sha256(b"recoverykey").hexdigest()
    
    try:
        recovery_id = create_recovery_key(user_id, recovery_hash)
        print(f"✓ Recovery key created with ID: {recovery_id}")
    except Exception as e:
        print(f"✗ Failed to create recovery key: {e}")
        return False
    
    # Test recovery key retrieval
    recovery_data = get_recovery_key_by_user_id(user_id)
    if recovery_data and recovery_data['key_hash'] == recovery_hash:
        print("✓ Recovery key retrieved")
    else:
        print("✗ Failed to retrieve recovery key")
        return False
    
    print("\n🎉 All database integration tests passed!")
    return True

if __name__ == "__main__":
    test_database_integration()