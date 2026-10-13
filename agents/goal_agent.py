
from database.database import get_connection


class GoalAgent:

    def create_goal(self, user_id, description):
        """Create a new wellness goal."""

        description = description.strip()

        if not description:
            return "Error: Goal description cannot be empty."

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO goals (user_id, description)
                VALUES (?, ?)
                """,
                (user_id, description)
            )

            connection.commit()

            return f"Goal created successfully! ID: {cursor.lastrowid}"

        except Exception as error:
            return f"Error creating goal: {error}"

        finally:
            connection.close()

    def view_goals(self, user_id):
        """Retrieve all goals belonging to a user."""

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT id, description, status
                FROM goals
                WHERE user_id = ?
                ORDER BY id
                """,
                (user_id,)
            )

            return cursor.fetchall()

        finally:
            connection.close()

    def complete_goal(self, user_id, goal_id):
        """Mark one of the user's goals as completed."""

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE goals
                SET status = 'completed'
                WHERE id = ? AND user_id = ?
                """,
                (goal_id, user_id)
            )

            connection.commit()

            if cursor.rowcount == 0:
                return "Goal not found for this user."

            return "Goal completed successfully!"

        finally:
            connection.close()
