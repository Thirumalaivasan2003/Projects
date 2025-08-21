#!/usr/bin/env python3
"""
Script to make the first user an admin for deployed app
"""

import sqlite3
import os

def make_first_user_admin():
    """Make the first user in the database an admin"""
    
    # Try different possible database paths for deployment
    possible_paths = [
        'instance/app.db',
        'app.db',
        '/tmp/app.db',
        './app.db'
    ]
    
    db_path = None
    for path in possible_paths:
        if os.path.exists(path):
            db_path = path
            break
    
    if not db_path:
        print("❌ Database file not found!")
        print("💡 Searched in:")
        for path in possible_paths:
            print(f"   - {path}")
        return
    
    print(f"✅ Found database at: {db_path}")
    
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
            
            # Check if already admin
            cursor.execute("SELECT is_admin FROM user WHERE id = ?", (user_id,))
            is_admin = cursor.fetchone()[0]
            
            if is_admin:
                print(f"✅ {username or email} is already an admin!")
            else:
                # Make them an admin
                cursor.execute("UPDATE user SET is_admin = 1 WHERE id = ?", (user_id,))
                conn.commit()
                
                print(f"✅ Successfully made {username or email} an admin!")
                print("🔑 You can now access the admin panel with these credentials:")
                print(f"   Email: {email}")
                if username:
                    print(f"   Username: {username}")
                print("   Password: [The password you used during registration]")
            
        else:
            print("❌ No users found in the database!")
            print("💡 Please create a user account first through the web interface.")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    make_first_user_admin()
