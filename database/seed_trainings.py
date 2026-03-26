from database.db import get_connection


trainings = [
    ("Inventaire Physique", "2026-01-02", "2026-01-31", "CNI Tunis", "Formateur CNI"),
    ("ISO 9001", "2026-02-10", "2026-02-14", "CNI Tunis", "Expert Qualité"),
    ("Audit Interne", "2026-03-05", "2026-03-07", "CNI Tunis", "Auditeur Senior")
]


def seed_trainings():
    conn = get_connection()
    cursor = conn.cursor()

    # ✅ Check if trainings already exist
    cursor.execute("SELECT COUNT(*) FROM trainings")
    count = cursor.fetchone()[0]

    if count > 0:
        print("Trainings already exist. Skipping seed.")
        conn.close()
        return

    # ✅ Insert only if table is empty
    cursor.executemany("""
        INSERT INTO trainings (title, start_date, end_date, location, trainers)
        VALUES (?, ?, ?, ?, ?)
    """, trainings)

    conn.commit()
    conn.close()

    print("Trainings inserted successfully.")


if __name__ == "__main__":
    seed_trainings()