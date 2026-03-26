from database.db import get_connection


def get_all_trainings():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT t.id, tt.title, t.start_date, t.end_date, t.location, t.trainers
        FROM trainings t
        JOIN training_types tt ON t.training_type_id = tt.id
    """)

    trainings = cursor.fetchall()
    conn.close()

    return trainings