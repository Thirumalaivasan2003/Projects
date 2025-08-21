#!/usr/bin/env python3
"""
Database migration script to add username field to User model
"""

import sqlite3
import os

def migrate_database():
    """Add username column to User table if it doesn't exist"""
    
    # Check if database file exists
    db_path = 'instance/app.db'
    if not os.path.exists(db_path):
        print("Database file not found. Creating new database...")
        return
    
    try:
        # Connect to the database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if username column already exists
        cursor.execute("PRAGMA table_info(user)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'username' not in columns:
            print("Adding username column to User table...")
            cursor.execute("ALTER TABLE user ADD COLUMN username VARCHAR(50)")
            print("✅ Username column added successfully!")
        else:
            print("✅ Username column already exists!")
        
        # Check if created_at column exists
        if 'created_at' not in columns:
            print("Adding created_at column to User table...")
            cursor.execute("ALTER TABLE user ADD COLUMN created_at DATETIME")
            print("✅ Created_at column added successfully!")
        else:
            print("✅ Created_at column already exists!")
            
        # Check if is_admin column exists
        if 'is_admin' not in columns:
            print("Adding is_admin column to User table...")
            cursor.execute("ALTER TABLE user ADD COLUMN is_admin BOOLEAN DEFAULT 0")
            print("✅ Is_admin column added successfully!")
        else:
            print("✅ Is_admin column already exists!")
            
        # Check if is_active column exists
        if 'is_active' not in columns:
            print("Adding is_active column to User table...")
            cursor.execute("ALTER TABLE user ADD COLUMN is_active BOOLEAN DEFAULT 1")
            print("✅ Is_active column added successfully!")
        else:
            print("✅ Is_active column already exists!")
            
        # Check if last_login column exists
        if 'last_login' not in columns:
            print("Adding last_login column to User table...")
            cursor.execute("ALTER TABLE user ADD COLUMN last_login DATETIME")
            print("✅ Last_login column added successfully!")
        else:
            print("✅ Last_login column already exists!")
        
        # Commit changes
        conn.commit()
        conn.close()
        
        print("🎉 Database migration completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during migration: {str(e)}")
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    print("🔄 Starting database migration...")
    migrate_database()
    print("✅ Migration script completed!")
