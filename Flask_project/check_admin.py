import sqlite3

# Connect to the database
conn = sqlite3.connect('instance/app.db')
cursor = conn.cursor()

# Check if the user table has the admin columns
cursor.execute("PRAGMA table_info(user)")
columns = cursor.fetchall()
print("User table columns:")
for col in columns:
    print(f"  {col[1]} ({col[2]})")

print("\nUsers in database:")
cursor.execute("SELECT id, username, email, is_admin, is_active FROM user")
users = cursor.fetchall()

if not users:
    print("No users found in database")
else:
    for user in users:
        print(f"ID: {user[0]}, Username: {user[1]}, Email: {user[2]}, Admin: {user[3]}, Active: {user[4]}")

conn.close()
