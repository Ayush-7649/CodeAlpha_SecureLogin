import sqlite3
import bcrypt

conn = sqlite3.connect('secure_users.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
''')

password = '12345'
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

try:
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', hashed))
    conn.commit()
    print("Admin user created successfully!")
except sqlite3.IntegrityError:
    print("Admin user already exists.")

conn.close()
