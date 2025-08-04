import pymysql
from pymysql.cursors import DictCursor
import os

# Simple database connection with basic error handling
def get_db_connection():
    try:
        return pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            database=os.getenv('DB_NAME', 'notes_db'),
            cursorclass=DictCursor,
            autocommit=True  # Simpler for small apps
        )
    except pymysql.Error as e:
        print(f"Database connection failed: {e}")
        raise

# Single reusable connection
connection = get_db_connection()