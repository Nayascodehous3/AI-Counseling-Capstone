from database.checkins import save_checkin, get_checkins
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from database.exercises import save_exercise, get_exercises
from agents.goal_agent import GoalAgent
from agents.resource_agent import ResourceAgent
from agents.progress_agent import ProgressAgent

router = APIRouter(
    prefix="/api/member4",
    tags=["Member 4 - Wellness Support"]
)

goal_agent = GoalAgent()
resource_agent = ResourceAgent()
progress_agent = ProgressAgent()


class GoalCreate(BaseModel):
    user_id: int = Field(gt=0)
    description: str = Field(min_length=1, max_length=500)


@router.post("/goals", status_code=201)
def create_goal(goal: GoalCreate):
    result = goal_agent.create_goal(
        goal.user_id,
        goal.description
    )

    if result.startswith("Error"):
        raise HTTPException(status_code=400, detail=result)

    return {"message": result}


@router.get("/goals/{user_id}")
def get_goals(user_id: int):
    if user_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid user ID")

    goals = goal_agent.view_goals(user_id)

    return {
        "user_id": user_id,
        "goals": [
            {
                "id": goal[0],
                "description": goal[1],
                "status": goal[2]
            }
            for goal in goals
        ]
    }


@router.patch("/goals/{user_id}/{goal_id}/complete")
def complete_goal(user_id: int, goal_id: int):
    result = goal_agent.complete_goal(user_id, goal_id)

    if result == "Goal not found for this user.":
        raise HTTPException(status_code=404, detail=result)

    return {"message": result}


@router.get("/resources/{concern}")
def get_resource(concern: str):
    return resource_agent.recommend_resource(concern)


@router.get("/progress/{user_id}")
def get_progress(user_id: int):
    result = progress_agent.get_progress(user_id)

    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])

    return result


class CheckinCreate(BaseModel):
    user_id: int = Field(gt=0)
    session_id: int = Field(gt=0)
    mood: str = Field(min_length=1, max_length=100)


@router.post("/checkins", status_code=201)
def create_checkin(checkin: CheckinCreate):
    result = save_checkin(
        checkin.user_id,
        checkin.session_id,
        checkin.mood
    )

    if "error" in result:
        raise HTTPException(
            status_code=400,
            detail=result["error"]
        )

    return result


@router.get("/checkins/{user_id}")
def list_checkins(user_id: int):
    if user_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid user ID"
        )

    return {
        "user_id": user_id,
        "checkins": get_checkins(user_id)
    }


class ExerciseCreate(BaseModel):
    user_id: int = Field(gt=0)
    exercise_name: str = Field(min_length=1, max_length=200)


@router.post("/exercises", status_code=201)
def create_exercise(exercise: ExerciseCreate):
    result = save_exercise(
        exercise.user_id,
        exercise.exercise_name
    )

    if "error" in result:
        raise HTTPException(
            status_code=400,
            detail=result["error"]
        )

    return result


@router.get("/exercises/{user_id}")
def list_exercises(user_id: int):
    if user_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid user ID"
        )

    return {
        "user_id": user_id,
        "exercises": get_exercises(user_id)
    }
