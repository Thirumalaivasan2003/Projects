#!/usr/bin/env python3
"""
Script to make the first user an admin
"""

import sqlite3
import os

def make_first_user_admin():
    """Make the first user in the database an admin"""
    
    db_path = 'instance/app.db'
    if not os.path.exists(db_path):
        print("❌ Database file not found!")
        return
    
    try:
        # Connect to the database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get the first user
        cursor.execute("SELECT id, email, username FROM user ORDER BY id LIMIT 1")
        user = cursor.fetchone()
        
        if user:
            user_id, email, username = user
            print(f"👤 Found user: {username or email} (ID: {user_id})")
            
            # Make them an admin
            cursor.execute("UPDATE user SET is_admin = 1 WHERE id = ?", (user_id,))
            conn.commit()
            
            print(f"✅ Successfully made {username or email} an admin!")
            print("🔑 You can now access the admin panel from the navigation menu.")
            
        else:
            print("❌ No users found in the database!")
            print("💡 Please create a user account first.")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    print("🔄 Making first user an admin...")
    make_first_user_admin()
    print("✅ Script completed!")
