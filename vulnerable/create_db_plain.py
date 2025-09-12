import sqlite3

# Creates a simple users.db with plaintext passwords
def create_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT)")
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES ('admin', '12345')")
    except Exception as e:
        print("User may already exist:", e)
    conn.commit()
    conn.close()
    print("Created DB with plaintext user: admin / 12345")

if __name__ == '__main__':
    create_db()
