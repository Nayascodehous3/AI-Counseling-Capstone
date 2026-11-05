
import unittest
from unittest.mock import patch
from database.checkins import save_checkin, get_checkins
from database.database import get_connection


class TestEmotionalCheckins(unittest.TestCase):

    def setUp(self):
        self.connection = get_connection()
        self.connection.execute(
            "INSERT INTO users (username) VALUES (?)",
            ("test_checkin_user",)
        )
        self.user_id = self.connection.execute(
            "SELECT id FROM users WHERE username = ?",
            ("test_checkin_user",)
        ).fetchone()[0]

        cursor = self.connection.execute(
            "INSERT INTO sessions (user_id) VALUES (?)",
            (self.user_id,)
        )
        self.session_id = cursor.lastrowid
        self.connection.commit()

    def tearDown(self):
        self.connection.execute(
            "DELETE FROM emotional_checkins WHERE user_id = ?",
            (self.user_id,)
        )
        self.connection.execute(
            "DELETE FROM sessions WHERE user_id = ?",
            (self.user_id,)
        )
        self.connection.execute(
            "DELETE FROM users WHERE id = ?",
            (self.user_id,)
        )
        self.connection.commit()
        self.connection.close()

    def test_save_checkin(self):
        result = save_checkin(
            self.user_id, self.session_id, "happy"
        )
        self.assertIn("checkin_id", result)

        checkins = get_checkins(self.user_id)
        self.assertEqual(len(checkins), 1)
        self.assertEqual(checkins[0]["mood"], "happy")

    def test_prevent_duplicate_checkin(self):
        first = save_checkin(
            self.user_id, self.session_id, "calm"
        )
        second = save_checkin(
            self.user_id, self.session_id, "calm"
        )

        self.assertEqual(
            first["checkin_id"],
            second["checkin_id"]
        )
        self.assertEqual(len(get_checkins(self.user_id)), 1)

    def test_invalid_session(self):
        result = save_checkin(
            self.user_id, -1, "happy"
        )
        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
