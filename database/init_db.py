from database.db import get_connection, get_schema_path


def init_database():
    """
    Creates all tables from schema.sql if they do not already exist.
    Safe to call on every app startup.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Check if the database has already been initialized
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='participants'
    """)
    already_exists = cursor.fetchone() is not None

    if not already_exists:
        schema_path = get_schema_path()
        with open(schema_path, "r", encoding="utf-8") as f:
            cursor.executescript(f.read())
        conn.commit()
        print("Database initialized from schema.sql")
    else:
        print("Database already exists. Skipping initialization.")

    conn.close()


if __name__ == "__main__":
    init_database()