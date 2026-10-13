
from agents.progress_agent import ProgressAgent
from database.database import get_connection, initialize_database

initialize_database()

# Find our fictional test user
connection = get_connection()

try:
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        ("test_student",)
    )
    result = cursor.fetchone()

    if result is None:
        raise RuntimeError("Run the database test first.")

    user_id = result[0]

finally:
    connection.close()

# Generate a progress report
agent = ProgressAgent()
progress = agent.get_progress(user_id)

print("\n===== WELLNESS PROGRESS REPORT =====")

for key, value in progress.items():
    print(f"{key}: {value}")
