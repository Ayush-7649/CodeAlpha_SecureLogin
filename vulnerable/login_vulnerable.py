import sqlite3
import sys

# ❌ Vulnerable login function - DO NOT USE IN PRODUCTION
def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Vulnerable to SQL Injection
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    print("[DEBUG] Executing query:", query)
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    if result:
        return True
    return False

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python login_vulnerable.py <username> <password>")
        sys.exit(1)
    user = sys.argv[1]
    pwd = sys.argv[2]
    ok = login(user, pwd)
    if ok:
        print("Login successful (vulnerable)")
    else:
        print("Invalid credentials (vulnerable)")
