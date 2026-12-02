import sqlite3
import hashlib
import os

# REMEDIATION 1: Secrets loaded from environment variables
SECRET_API_KEY = os.environ.get("API_KEY", "load_from_environment")

def hash_password(password):
    # REMEDIATION 2: Hashing passwords with a random salt
    salt = os.urandom(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + pwd_hash

def setup_database():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password BLOB)''')
    
    hashed_pw = hash_password("password123")
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', hashed_pw))
    conn.commit()
    return conn

def login(conn):
    print("=== SECURE LOGIN SYSTEM ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    cursor = conn.cursor()
    
    # REMEDIATION 3: Parameterized queries prevent SQL Injection
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    
    user = cursor.fetchone()

    if user:
        stored_hash = user[2]
        salt = stored_hash[:16]
        stored_pwd_hash = stored_hash[16:]
        
        entered_pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
        
        if entered_pwd_hash == stored_pwd_hash:
            print(f"\n[+] Login successful! Welcome, {user[1]}.")
        else:
            print("\n[-] Login failed. Invalid credentials.")
    else:
        print("\n[-] Login failed. Invalid credentials.")

if __name__ == "__main__":
    db_connection = setup_database()
    login(db_connection)