from database.db import get_connection


def cin_exists(cin):
    """
    Check if a participant with the given CIN already exists.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM participants WHERE cin = ?",
        (cin,)
    )
    exists = cursor.fetchone() is not None

    conn.close()
    return exists


def add_participant(data):
    """
    Insert a new participant into the database.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO participants (
            first_name_fr,
            last_name_fr,
            first_name_ar,
            last_name_ar,
            cin,
            email,
            phone,
            enterprise,
            service
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    participant_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return participant_id
