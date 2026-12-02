import sqlite3

# VULNERABILITY 1: Hardcoded Secret
SECRET_API_KEY = "super_secret_admin_key_12345"

def setup_database():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)''')
    
    # VULNERABILITY 2: Plaintext Passwords
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'password123')")
    cursor.execute("INSERT INTO users (username, password) VALUES ('alice', 'wonderland')")
    conn.commit()
    return conn

def login(conn):
    print("=== VULNERABLE LOGIN SYSTEM ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    cursor = conn.cursor()
    
    # VULNERABILITY 3: SQL Injection (SQLi)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    print(f"\n[DEBUG] Executing Query: {query}")
    
    cursor.execute(query)
    user = cursor.fetchone()

    if user:
        print(f"\n[+] Login successful! Welcome, {user[1]}.")
        print(f"[DEBUG] Your API key is: {SECRET_API_KEY}")
    else:
        print("\n[-] Login failed. Invalid credentials.")

if __name__ == "__main__":
    db_connection = setup_database()
    login(db_connection)