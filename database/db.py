import sqlite3
import os
import sys


def get_base_path():
    """
    Returns the correct base path whether running as .exe or in development.
    """
    if hasattr(sys, "_MEIPASS"):
        # Running as a PyInstaller .exe
        return os.path.dirname(sys.executable)
    else:
        # Running in development (this file is inside /database/, so go up one level)
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_db_path():
    """
    Returns the full path to the SQLite database file.
    Creates the /data/ folder if it does not exist.
    """
    db_folder = os.path.join(get_base_path(), "data")
    os.makedirs(db_folder, exist_ok=True)
    return os.path.join(db_folder, "cni.db")


def get_schema_path():
    """
    Returns the full path to schema.sql.
    Works both in development and inside a PyInstaller .exe.
    """
    if hasattr(sys, "_MEIPASS"):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "database", "schema.sql")


def get_connection():
    """
    Opens and returns a SQLite connection.
    Enables foreign key enforcement on every connection.
    """
    conn = sqlite3.connect(get_db_path())
    conn.execute("PRAGMA foreign_keys = ON")
    return conn