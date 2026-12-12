import sqlite3
from getpass import getpass
from werkzeug.security import generate_password_hash
from app import DATABASE

username = input("Enter teacher username: ").strip()
password = getpass("Enter new teacher password: ")

if not username or len(password) < 8:
    print("Username is required and password must be at least 8 characters.")
else:
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO teachers (username, password_hash)
        VALUES (?, ?)
        ON CONFLICT(username)
        DO UPDATE SET password_hash = excluded.password_hash
    """, (username, generate_password_hash(password)))

    conn.commit()
    conn.close()

    print("Teacher password saved successfully!")