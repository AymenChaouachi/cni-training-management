from database.db import get_connection


def get_all_trainings():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, start_date, end_date, location, trainers FROM trainings")
    trainings = cursor.fetchall()

    print("DEBUG - Trainings fetched from DB:", trainings)

    conn.close()
    return trainings
