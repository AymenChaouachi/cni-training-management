import sqlite3
import os

DB_PATH = os.path.join("data", "cni.db")
SCHEMA_PATH = os.path.join("database", "schema.sql")

def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_database()
