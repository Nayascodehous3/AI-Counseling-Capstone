
import sqlite3
from database.database import get_connection


def save_exercise(user_id, exercise_name):
    exercise_name = exercise_name.strip()

    if not exercise_name:
        return {"error": "Exercise name cannot be empty."}

    connection = get_connection()

    try:
        user = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user is None:
            return {"error": "User not found."}

        cursor = connection.execute(
            """
            INSERT INTO completed_exercises
                (user_id, exercise_name)
            VALUES (?, ?)
            """,
            (user_id, exercise_name)
        )

        connection.commit()

        return {
            "message": "Exercise saved successfully!",
            "exercise_id": cursor.lastrowid
        }

    except sqlite3.Error as error:
        connection.rollback()
        return {"error": str(error)}

    finally:
        connection.close()


def get_exercises(user_id):
    connection = get_connection()

    try:
        rows = connection.execute(
            """
            SELECT id, exercise_name, completed_at
            FROM completed_exercises
            WHERE user_id = ?
            ORDER BY completed_at DESC, id DESC
            """,
            (user_id,)
        ).fetchall()

        return [
            {
                "id": row[0],
                "exercise_name": row[1],
                "completed_at": row[2]
            }
            for row in rows
        ]

    finally:
        connection.close()
