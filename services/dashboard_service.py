from database.db import get_connection


def get_participants_count_per_training():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tt.title, COUNT(DISTINCT a.participant_id)
        FROM trainings t
        JOIN training_types tt ON t.training_type_id = tt.id
        LEFT JOIN attendance a ON t.id = a.training_id
        GROUP BY t.id
    """)

    data = cursor.fetchall()
    conn.close()
    return data


def get_attendance_stats(training_id, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            SUM(CASE WHEN present = 1 THEN 1 ELSE 0 END),
            SUM(CASE WHEN present = 0 THEN 1 ELSE 0 END)
        FROM attendance
        WHERE training_id = ? AND date = ?
    """, (training_id, date))

    result = cursor.fetchone()
    conn.close()

    return result if result else (0, 0)

def get_satisfaction_averages(training_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            AVG(environment),
            AVG(trainer),
            AVG(objectives),
            AVG(services)
        FROM satisfaction
        WHERE training_id = ?
    """, (training_id,))

    result = cursor.fetchone()
    conn.close()

    return result if result else (0, 0, 0, 0)