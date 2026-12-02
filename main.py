from api.member4_routes import router as member4_router
from api.integration_routes import router as integration_router
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agents.goal_agent import GoalAgent
from agents.resource_agent import ResourceAgent
from agents.progress_agent import ProgressAgent
from database.database import initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="AI Counseling Capstone - Member 4 API",
    description=(
        "Prototype wellness goal, resource, and progress API. "
        "Not a replacement for professional mental health care."
    ),
    version="0.1.0",
    lifespan=lifespan
)
app.router.include_router(member4_router)
app.router.include_router(integration_router)

goal_agent = GoalAgent()
resource_agent = ResourceAgent()
progress_agent = ProgressAgent()


class GoalCreate(BaseModel):
    user_id: int = Field(gt=0)
    description: str = Field(min_length=1, max_length=500)


@app.get("/")
def home():
    return {
        "message": "Member 4 API is running",
        "status": "ok"
    }


@app.post("/goals", status_code=201)
def create_goal(goal: GoalCreate):
    result = goal_agent.create_goal(
        goal.user_id,
        goal.description
    )

    if result.startswith("Error:") or result.startswith("Error creating"):
        raise HTTPException(status_code=400, detail=result)

    return {"message": result}


@app.get("/goals/{user_id}")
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


@app.patch("/goals/{user_id}/{goal_id}/complete")
def complete_goal(user_id: int, goal_id: int):
    result = goal_agent.complete_goal(user_id, goal_id)

    if result == "Goal not found for this user.":
        raise HTTPException(status_code=404, detail=result)

    return {"message": result}


@app.get("/resources/{concern}")
def get_resource(concern: str):
    return resource_agent.recommend_resource(concern)


@app.get("/progress/{user_id}")
def get_progress(user_id: int):
    result = progress_agent.get_progress(user_id)

    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])

    return result
