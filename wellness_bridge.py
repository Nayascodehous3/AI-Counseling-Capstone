from agents.goal_agent import GoalAgent
from agents.resource_agent import ResourceAgent
from agents.progress_agent import ProgressAgent
from database.checkins import save_checkin
from database.database import get_connection


def add_wellness_data(result, concern=None):
    user_id = result["user_id"]
    session_id = result["session_id"]

    for name, value in (
        ("User ID", user_id),
        ("Session ID", session_id),
    ):
        if type(value) is not int or value <= 0:
            raise ValueError(f"{name} must be a positive integer.")

    if concern is not None:
        if not isinstance(concern, str) or not concern.strip():
            raise ValueError("Concern must be nonempty text.")

    # Verify ownership before reading or saving user activity.
    connection = get_connection()
    try:
        session = connection.execute(
            "SELECT id FROM sessions WHERE id = ? AND user_id = ?",
            (session_id, user_id),
        ).fetchone()
    finally:
        connection.close()

    if session is None:
        raise ValueError("Session not found for this user.")

    # Crisis responses do not receive ordinary wellness additions.
    if result["risk_level"] == "Crisis":
        return result

    rows = GoalAgent().view_goals(user_id)
    goals = [
        {
            "id": row[0],
            "description": row[1],
            "status": row[2],
        }
        for row in rows
    ]

    resources = []
    if concern is not None:
        resources.append(
            ResourceAgent().recommend_resource(concern)
        )

    # Save only an actual prediction, never an invented mood.
    if result["emotion"] is not None:
        saved = save_checkin(
            user_id, session_id, result["emotion"]
        )
        if "error" in saved:
            raise RuntimeError(
                f"Check-in storage failed: {saved['error']}"
            )

    # Retrieve progress after saving so the count is current.
    progress = ProgressAgent().get_progress(user_id)
    if "error" in progress:
        raise RuntimeError(progress["error"])

    result["goals"] = goals
    result["resources"] = resources
    result["progress"] = progress

    return result