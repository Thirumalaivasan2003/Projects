#!/usr/bin/env python3
"""
Script to check admin credentials in the database
"""

import sqlite3
import os

def check_admin_credentials():
    """Check admin credentials in the database"""
    
    db_path = 'instance/app.db'
    if not os.path.exists(db_path):
        print("❌ Database file not found!")
        return
    
    try:
        # Connect to the database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check all users and their admin status
        cursor.execute("SELECT id, email, username, is_admin, is_active FROM user")
        users = cursor.fetchall()
        
        if not users:
            print("❌ No users found in the database!")
            print("💡 Please create a user account first.")
            return
        
        print("👥 Users in database:")
        print("-" * 50)
        
        admin_users = []
        
        for user in users:
            user_id, email, username, is_admin, is_active = user
            status = "✅ Admin" if is_admin else "👤 User"
            active_status = "🟢 Active" if is_active else "🔴 Inactive"
            display_name = username if username else email
            
            print(f"ID: {user_id} | {display_name} | {status} | {active_status}")
            
            if is_admin:
                admin_users.append((email, username))
        
        print("-" * 50)
        
        if admin_users:
            print("🔑 Admin Login Credentials:")
            print("-" * 50)
            for email, username in admin_users:
                print(f"Email: {email}")
                if username:
                    print(f"Username: {username}")
                print("Password: [The password you set during registration]")
                print("-" * 30)
        else:
            print("❌ No admin users found!")
            print("💡 Run 'python make_admin.py' to make the first user an admin.")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    check_admin_credentials()
