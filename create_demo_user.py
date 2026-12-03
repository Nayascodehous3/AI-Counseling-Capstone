
from database.database import (
    initialize_database,
    get_connection
)


def create_demo_user():
    initialize_database()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        username = "mindspace_demo"

        # Create fictional demonstration user
        cursor.execute("""
            INSERT OR IGNORE INTO users (username)
            VALUES (?)
        """, (username,))

        cursor.execute("""
            SELECT id FROM users
            WHERE username = ?
        """, (username,))

        user_id = cursor.fetchone()[0]

        # Check for an existing demo session
        cursor.execute("""
            SELECT id FROM sessions
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 1
        """, (user_id,))

        existing_session = cursor.fetchone()

        if existing_session:
            session_id = existing_session[0]
        else:
            cursor.execute("""
                INSERT INTO sessions (user_id)
                VALUES (?)
            """, (user_id,))

            session_id = cursor.lastrowid

        connection.commit()

        print("\n" + "=" * 40)
        print("MINDSPACE DEMO ACCOUNT")
        print("=" * 40)
        print(f"Username: {username}")
        print(f"User ID: {user_id}")
        print(f"Session ID: {session_id}")
        print("Demo account is ready!")
        print("=" * 40)

    finally:
        connection.close()


if __name__ == "__main__":
    create_demo_user()
