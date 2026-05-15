import sqlite3
import hashlib

def hash_password(password):
    """Hash a plain text password using SHA-256 and return the hex digest."""
    return hashlib.sha256(password.encode()).hexdigest()

def username_exists(username):
    """Check if a username already exists in the database."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def register_user(username, password):
    """Register a new user by storing their username and hashed password."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    try:
        password_hash = hash_password(password)
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", 
                       (username, password_hash))
        conn.commit()
        print(f"User '{username}' registered successfully!")
    except sqlite3.IntegrityError:
        print(f"Error: Username '{username}' already exists.")
    finally:
        conn.close()

def login_user(username, password):
    """Validate login credentials and enforce lockout after 3 failed attempts."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT password_hash, failed_attempts, is_locked FROM users WHERE username = ?", 
                   (username,))
    result = cursor.fetchone()

    if not result:
        print("Error: Username not found.")
        conn.close()
        return "not_found"

    password_hash, failed_attempts, is_locked = result

    # Check if account is locked
    if is_locked:
        print("Account is locked due to too many failed attempts. Contact admin.")
        conn.close()
        return "locked"

    # Check if password matches
    if hash_password(password) == password_hash:
        print(f"Welcome, {username}! Login successful.")
        reset_failed_attempts(username, cursor, conn)
        conn.close()
        return "success"
    else:
        # Increment failed attempt counter
        failed_attempts += 1
        print(f"Incorrect password. Failed attempts: {failed_attempts}/3")
        if failed_attempts >= 3:
            cursor.execute("UPDATE users SET failed_attempts = ?, is_locked = 1 WHERE username = ?", 
                           (failed_attempts, username))
            print("Account locked after 3 failed attempts!")
            conn.commit()
            conn.close()
            return "locked"
        else:
            cursor.execute("UPDATE users SET failed_attempts = ? WHERE username = ?", 
                           (failed_attempts, username))
            conn.commit()
            conn.close()
            return "failed"

def reset_failed_attempts(username, cursor, conn):
    """Reset the failed attempt counter to 0 after a successful login."""
    cursor.execute("UPDATE users SET failed_attempts = 0 WHERE username = ?", (username,))
    conn.commit()