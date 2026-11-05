
import unittest
from uuid import uuid4

from database.database import get_connection
from database.exercises import save_exercise, get_exercises
from agents.progress_agent import ProgressAgent


class TestExerciseTracking(unittest.TestCase):

    def setUp(self):
        self.connection = get_connection()

        username = f"exercise_test_{uuid4().hex}"
        cursor = self.connection.execute(
            "INSERT INTO users (username) VALUES (?)",
            (username,)
        )
        self.user_id = cursor.lastrowid
        self.connection.commit()

    def tearDown(self):
        try:
            self.connection.execute(
                "DELETE FROM completed_exercises WHERE user_id = ?",
                (self.user_id,)
            )
            self.connection.execute(
                "DELETE FROM users WHERE id = ?",
                (self.user_id,)
            )
            self.connection.commit()
        finally:
            self.connection.close()

    def test_save_exercise(self):
        result = save_exercise(
            self.user_id, "5-minute breathing exercise"
        )

        self.assertIn("exercise_id", result)

        exercises = get_exercises(self.user_id)
        self.assertEqual(len(exercises), 1)
        self.assertEqual(
            exercises[0]["exercise_name"],
            "5-minute breathing exercise"
        )

    def test_invalid_user(self):
        result = save_exercise(
            -1, "Mindfulness exercise"
        )

        self.assertIn("error", result)

    def test_empty_exercise_name(self):
        result = save_exercise(self.user_id, "   ")

        self.assertIn("error", result)

    def test_progress_updates(self):
        before = ProgressAgent().get_progress(self.user_id)

        save_exercise(
            self.user_id, "10-minute mindfulness exercise"
        )

        after = ProgressAgent().get_progress(self.user_id)

        self.assertEqual(
            after["completed_exercises"],
            before["completed_exercises"] + 1
        )


if __name__ == "__main__":
    unittest.main()
