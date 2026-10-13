
from agents.goal_agent import GoalAgent
from database.database import get_connection, initialize_database

initialize_database()

agent = GoalAgent()

# Use the fictional user created in our earlier test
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

# Test creating a goal
print("\nCreating a new goal:")
result = agent.create_goal(
    user_id,
    "Take a 10-minute walk three times a week"
)
print(result)

# Test viewing goals
print("\nCurrent goals:")
goals = agent.view_goals(user_id)

for goal in goals:
    print(goal)

# Test completing the newest goal
if goals:
    newest_goal_id = goals[-1][0]

    print("\nCompleting goal:")
    print(agent.complete_goal(user_id, newest_goal_id))

# Verify updated goals
print("\nUpdated goals:")

for goal in agent.view_goals(user_id):
    print(goal)
