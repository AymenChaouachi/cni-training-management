import sqlite3
import os
import sys


def get_base_path():
    """
    Returns correct base path (works in dev and .exe)
    """
    if hasattr(sys, "_MEIPASS"):
        # Running as .exe
        return os.path.dirname(sys.executable)
    else:
        # Running in development
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_db_path():
    base_path = get_base_path()

    db_folder = os.path.join(base_path, "data")
    os.makedirs(db_folder, exist_ok=True)

    return os.path.join(db_folder, "cni.db")


def get_schema_path():
    import sys

    if hasattr(sys, "_MEIPASS"):
        # Running inside exe
        base_path = sys._MEIPASS
    else:
        # Running in dev
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    return os.path.join(base_path, "database", "schema.sql")


def init_database():
    db_path = get_db_path()
    schema_path = get_schema_path()

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check if tables already exist
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='participants'
    """)

    exists = cursor.fetchone()

    if not exists:
        with open(schema_path, "r", encoding="utf-8") as f:
            cursor.executescript(f.read())

        conn.commit()
        print("Database created and initialized.")

    else:
        print("Database already exists. No initialization needed.")

    conn.close()


if __name__ == "__main__":
    init_database()