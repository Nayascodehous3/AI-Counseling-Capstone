from api.member4_routes import router as member4_router
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from agents.goal_agent import GoalAgent
from agents.resource_agent import ResourceAgent
from agents.progress_agent import ProgressAgent
from database.database import initialize_database
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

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
app.include_router(member4_router)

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

from typing import Literal
from coordinator_agent import CoordinatorAgent
from database.database import get_connection

coordinator = CoordinatorAgent()


class ChatRequest(BaseModel):
    user_id: int = Field(gt=0)
    session_id: int = Field(gt=0)
    message: str = Field(min_length=1, max_length=5000)
    support_type: Literal["CBT", "ACT"] = "CBT"
    concern: str | None = Field(
        default=None, min_length=1, max_length=100
    )


@app.post("/api/chat", tags=["Integrated Chat"])
def chat(request: ChatRequest):
    # Validate ownership before processing, including Crisis requests.
    connection = get_connection()
    try:
        session = connection.execute(
            "SELECT id FROM sessions WHERE id = ? AND user_id = ?",
            (request.session_id, request.user_id),
        ).fetchone()
    finally:
        connection.close()

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found for this user.",
        )

    try:
        return coordinator.process_message(
            message=request.message,
            user_id=request.user_id,
            session_id=request.session_id,
            support_type=request.support_type,
            include_wellness=True,
            concern=request.concern,
        )
    except (TypeError, ValueError) as error:
        raise HTTPException(
            status_code=400, detail=str(error)
        ) from error
    except (FileNotFoundError, RuntimeError) as error:
        raise HTTPException(
            status_code=503,
            detail="A required system component failed.",
        ) from error
    # ==========================================
# MINDSPACE FRONTEND INTEGRATION
# ==========================================

FRONTEND_DIR = Path(__file__).resolve().parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static"
)


@app.get("/mindspace", include_in_schema=False)
def serve_frontend():
    return FileResponse(
        str(FRONTEND_DIR / "index.html")
    )

# ==========================================
# LOCAL DEMONSTRATION USER CONFIGURATION
# ==========================================

@app.post("/api/demo/setup", tags=["Demo Setup"])
def setup_demo_user():
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT OR IGNORE INTO users (username)
            VALUES (?)
            """,
            ("mindspace_demo",)
        )

        user = connection.execute(
            """
            SELECT id FROM users
            WHERE username = ?
            """,
            ("mindspace_demo",)
        ).fetchone()

        user_id = user[0]

        session = connection.execute(
            """
            SELECT id FROM sessions
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (user_id,)
        ).fetchone()

        if session is None:
            cursor = connection.execute(
                """
                INSERT INTO sessions (user_id)
                VALUES (?)
                """,
                (user_id,)
            )

            session_id = cursor.lastrowid

        else:
            session_id = session[0]

        connection.commit()

        return {
            "user_id": user_id,
            "session_id": session_id,
            "username": "mindspace_demo",
            "status": "success"
        }

    except Exception as error:
        connection.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to initialize demonstration user."
        ) from error

    finally:
        connection.close()
