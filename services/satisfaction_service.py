from database.db import get_connection


def save_satisfaction(training_id, environment, trainer, objectives, services, suggestion):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO satisfaction (
            training_id,
            environment,
            trainer,
            objectives,
            services,
            suggestion
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (training_id, environment, trainer, objectives, services, suggestion))

    conn.commit()
    conn.close()