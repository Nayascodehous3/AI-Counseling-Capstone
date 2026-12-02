
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from integration.safety_adapter import evaluate_and_refer

router = APIRouter(prefix="/api", tags=["Agent Integration"])


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    concern: str = Field(default="unknown", max_length=100)


@router.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    result = evaluate_and_refer(message)

    # This endpoint is for controlled prototype testing only.
    # The keyword-based safety logic is not clinically validated.
    return {
        "status": "prototype",
        "user_message": message,
        "safety": result["safety"],
        "referrals": result["referrals"],
        "disclaimer": (
            "Educational wellness prototype only. "
            "Not a substitute for professional mental health care "
            "or emergency services."
        )
    }
