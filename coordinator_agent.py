# Connects intake and emotion prediction.
# Other team agents are not connected yet.

import json

from intake_agent import collect_intake
from emotion_agent import EmotionAgent


class CoordinatorAgent:
    def __init__(self):
        self.emotion_agent = EmotionAgent()

    def process_message(self, message, user_id=None, session_id=None):
        if not isinstance(message, str):
            raise TypeError("Message must be text.")

        message = message.strip()

        if not message:
            raise ValueError("Please enter a message.")

        emotion_result = self.emotion_agent.predict(message)

        return {
            "user_id": user_id,
            "session_id": session_id,
            "message": emotion_result["message"],
            "emotion": emotion_result["emotion"],
            "risk_level": None,
            "support_type": None,
            "response": None,
            "referrals": [],
            "resources": [],
            "goals": [],
            "progress": None,
        }


if __name__ == "__main__":
    coordinator = CoordinatorAgent()
    intake = collect_intake()

    result = coordinator.process_message(
        message=intake["message"],
        user_id="demo-user-001",
        session_id="demo-session-001",
    )

    print(json.dumps(result, indent=2))
    print("Other team agents are not connected yet.")