
import sqlite3
from database.database import get_connection


def save_checkin(user_id, session_id, mood):
    mood = mood.strip()

    if not mood:
        return {"error": "Mood cannot be empty."}

    if session_id is None:
        return {"error": "Session ID is required."}

    connection = get_connection()

    try:
        session = connection.execute(
            """
            SELECT id FROM sessions
            WHERE id = ? AND user_id = ?
            """,
            (session_id, user_id)
        ).fetchone()

        if session is None:
            return {"error": "Session not found for this user."}

        # Prevent duplicate check-ins with the same mood
        # within the same session.
        existing = connection.execute(
            """
            SELECT id FROM emotional_checkins
            WHERE user_id = ?
              AND session_id = ?
              AND mood = ?
            """,
            (user_id, session_id, mood)
        ).fetchone()

        if existing:
            return {
                "message": "Check-in already saved.",
                "checkin_id": existing[0]
            }

        cursor = connection.execute(
            """
            INSERT INTO emotional_checkins
                (user_id, session_id, mood)
            VALUES (?, ?, ?)
            """,
            (user_id, session_id, mood)
        )

        connection.commit()

        return {
            "message": "Emotional check-in saved successfully!",
            "checkin_id": cursor.lastrowid
        }

    except sqlite3.Error as error:
        connection.rollback()
        return {"error": str(error)}

    finally:
        connection.close()


def get_checkins(user_id):
    connection = get_connection()

    try:
        rows = connection.execute(
            """
            SELECT id, session_id, mood, created_at
            FROM emotional_checkins
            WHERE user_id = ?
            ORDER BY created_at DESC, id DESC
            """,
            (user_id,)
        ).fetchall()

        return [
            {
                "id": row[0],
                "session_id": row[1],
                "mood": row[2],
                "created_at": row[3]
            }
            for row in rows
        ]

    finally:
        connection.close()
