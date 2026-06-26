
import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Kush0930!",  # <-- CHANGE THIS
            database="student_db"
        )
        return connection
    except Error as e:
        print(f"\n[ERROR] Could not connect to MySQL: {e}")
        print("  -> Make sure MySQL is running and your password is correct in utils/db.py\n")
        return None


def initialize_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Kush0930!"  # <-- CHANGE THIS TOO
        )
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
        print("[OK] Database 'student_db' ready.")
        cursor.execute("USE student_db")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id     INT AUTO_INCREMENT PRIMARY KEY,
                name   VARCHAR(100) NOT NULL,
                age    INT NOT NULL,
                branch VARCHAR(100) NOT NULL,
                email  VARCHAR(150) NOT NULL UNIQUE
            )
        """)
        print("[OK] Table 'students' ready.")
        cursor.close()
        connection.close()
    except Error as e:
        print(f"\n[ERROR] Database initialization failed: {e}")
        print("  -> Check your MySQL credentials in utils/db.py\n")
        exit(1)