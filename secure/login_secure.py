import sqlite3
import bcrypt
import sys

if len(sys.argv) != 3:
    print("Usage: python login_secure.py <username> <password>")
    sys.exit(1)

username = sys.argv[1]
password = sys.argv[2]

conn = sqlite3.connect('secure_users.db')
cursor = conn.cursor()

cursor.execute("SELECT password FROM users WHERE username=?", (username,))
result = cursor.fetchone()

if result and bcrypt.checkpw(password.encode(), result[0]):
    print("Login successful (secure)")
else:
    print("Invalid credentials")

conn.close()
