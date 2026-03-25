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
    """
    Returns path to SQLite database
    """
    base_path = get_base_path()

    db_folder = os.path.join(base_path, "data")
    os.makedirs(db_folder, exist_ok=True)

    return os.path.join(db_folder, "cni.db")


def get_connection():
    """
    Returns a database connection
    """
    db_path = get_db_path()
    return sqlite3.connect(db_path)