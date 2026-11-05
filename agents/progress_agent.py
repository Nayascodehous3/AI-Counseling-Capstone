
from database.database import get_connection


class ProgressAgent:
    """Summarizes a user's recorded wellness activities."""

    def get_progress(self, user_id):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            # Verify the user exists
            cursor.execute(
                "SELECT id FROM users WHERE id = ?",
                (user_id,)
            )

            if cursor.fetchone() is None:
                return {"error": "User not found."}

            # Count goals by status
            cursor.execute(
                """
                SELECT status, COUNT(*)
                FROM goals
                WHERE user_id = ?
                GROUP BY status
                """,
                (user_id,)
            )

            goal_counts = dict(cursor.fetchall())

            active = goal_counts.get("active", 0)
            completed = goal_counts.get("completed", 0)
            total = active + completed

            completion_rate = (
                round((completed / total) * 100, 1)
                if total > 0 else 0.0
            )

            # Count emotional check-ins
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM emotional_checkins
                WHERE user_id = ?
                """,
                (user_id,)
            )
            checkins = cursor.fetchone()[0]

            # Count completed exercises
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM completed_exercises
                WHERE user_id = ?
                """,
                (user_id,)
            )
            exercises = cursor.fetchone()[0]

            return {
                "user_id": user_id,
                "total_goals": total,
                "active_goals": active,
                "completed_goals": completed,
                "completion_rate": completion_rate,
                "emotional_checkins": checkins,
                "completed_exercises": exercises,
                "disclaimer": (
                    "These activity statistics do not measure "
                    "mental health or replace professional care."
                )
            }

        finally:
            connection.close()
