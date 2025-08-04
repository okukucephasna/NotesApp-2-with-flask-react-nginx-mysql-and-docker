from db import connection
from werkzeug.security import generate_password_hash, check_password_hash

def create_tables():
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL
            )
            """)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                content TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
            """)
        connection.commit()
    except Exception as e:
        print(f"Error creating tables: {e}")
        connection.rollback()

def create_user(email, password):
    """Create user with hashed password"""
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (email, password) VALUES (%s, %s)",
                (email, generate_password_hash(password))
            )
        connection.commit()
        return True
    except Exception as e:
        print(f"Error creating user: {e}")
        return False

def verify_user(email, password):
    """Verify user credentials"""
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, password FROM users WHERE email = %s",
                (email,)
            )
            user = cursor.fetchone()
            if user and check_password_hash(user['password'], password):
                return user['id']
        return None
    except Exception as e:
        print(f"Error verifying user: {e}")
        return None