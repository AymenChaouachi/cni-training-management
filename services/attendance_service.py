from database.db import get_connection


def get_participants_by_training(training_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            p.id,
            p.first_name_fr,
            p.last_name_fr,
            p.first_name_ar,
            p.last_name_ar
        FROM participants p
        JOIN attendance a ON p.id = a.participant_id
        WHERE a.training_id = ?
        GROUP BY p.id
    """, (training_id,))

    rows = cursor.fetchall()
    conn.close()
    return rows


def save_attendance(participant_id, training_id, date, present):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if already exists
    cursor.execute("""
        SELECT id FROM attendance
        WHERE participant_id = ? AND training_id = ? AND date = ?
    """, (participant_id, training_id, date))

    existing = cursor.fetchone()

    if existing:
        cursor.execute("""
            UPDATE attendance
            SET present = ?
            WHERE id = ?
        """, (present, existing[0]))
    else:
        cursor.execute("""
            INSERT INTO attendance (participant_id, training_id, date, present)
            VALUES (?, ?, ?, ?)
        """, (participant_id, training_id, date, present))

    conn.commit()
    conn.close()
