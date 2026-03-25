import sqlite3
import os

# Absolute path to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Absolute path to the database file
DB_PATH = os.path.join(BASE_DIR, "data", "cni.db")


def get_connection():
    return sqlite3.connect(DB_PATH)
