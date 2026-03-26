from database.db import get_connection


# Step 1: define the training types (templates)
TRAINING_TYPES = [
    ("Inventaire Physique", 30),
    ("ISO 9001",             5),
    ("Audit Interne",        3),
]

# Step 2: define the sessions (linked to types by title)
#   format: (type_title, start_date, location, trainers)
TRAINING_SESSIONS = [
    ("Inventaire Physique", "2026-01-02", "CNI Tunis",  "Formateur CNI"),
    ("ISO 9001",            "2026-02-10", "CNI Tunis",  "Expert Qualité"),
    ("Audit Interne",       "2026-03-05", "CNI Tunis",  "Auditeur Senior"),
]


def seed_trainings():
    conn = get_connection()
    cursor = conn.cursor()

    # Only seed if the tables are completely empty
    cursor.execute("SELECT COUNT(*) FROM training_types")
    if cursor.fetchone()[0] > 0:
        print("Seed data already exists. Skipping.")
        conn.close()
        return

    # Insert training types
    cursor.executemany("""
        INSERT INTO training_types (title, duration)
        VALUES (?, ?)
    """, TRAINING_TYPES)

    # Insert training sessions, calculating end_date from duration
    from datetime import datetime, timedelta

    for type_title, start_date_str, location, trainers in TRAINING_SESSIONS:
        # Get the type id and duration we just inserted
        cursor.execute(
            "SELECT id, duration FROM training_types WHERE title = ?",
            (type_title,)
        )
        row = cursor.fetchone()
        if not row:
            continue
        type_id, duration = row

        start = datetime.strptime(start_date_str, "%Y-%m-%d")
        end   = start + timedelta(days=duration - 1)

        cursor.execute("""
            INSERT INTO trainings (training_type_id, start_date, end_date, location, trainers)
            VALUES (?, ?, ?, ?, ?)
        """, (
            type_id,
            start.strftime("%Y-%m-%d"),
            end.strftime("%Y-%m-%d"),
            location,
            trainers
        ))

    conn.commit()
    conn.close()
    print("Seed data inserted successfully.")


if __name__ == "__main__":
    seed_trainings()