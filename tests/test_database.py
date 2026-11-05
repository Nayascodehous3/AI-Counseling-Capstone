
from database.database import get_connection, initialize_database

initialize_database()

connection = get_connection()

try:
    cursor = connection.cursor()

    # Create a fictional test user
    cursor.execute(
        "INSERT OR IGNORE INTO users (username) VALUES (?)",
        ("test_student",)
    )

    # Find the test user's ID
    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        ("test_student",)
    )
    user_id = cursor.fetchone()[0]

    # Add a sample wellness goal
    cursor.execute(
        "INSERT INTO goals (user_id, description) VALUES (?, ?)",
        (user_id, "Practice deep breathing for 5 minutes daily")
    )

    connection.commit()

    # Display the user's goals
    cursor.execute(
        "SELECT id, description, status FROM goals WHERE user_id = ?",
        (user_id,)
    )

    print("\nUser Goals:")

    for goal in cursor.fetchall():
        print(goal)

finally:
    connection.close()
