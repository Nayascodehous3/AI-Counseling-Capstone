# Connects intake, safety screening, referrals, and emotion prediction.

import json

from intake_agent import collect_intake
from emotion_agent import EmotionAgent
from COSC490_Project5.agents.safety_agent import SafetyAgent
from COSC490_Project5.agents.referral_agent import ReferralAgent


class CoordinatorAgent:
    def __init__(self):
        self.safety_agent = SafetyAgent()
        self.referral_agent = ReferralAgent()
        self.emotion_agent = None

    def process_message(self, message, user_id=None, session_id=None):
        if not isinstance(message, str):
            raise TypeError("Message must be text.")

        message = message.strip()

        if not message:
            raise ValueError("Please enter a message.")

        # Safety must be assessed before emotion or ordinary support.
        try:
            safety = self.safety_agent.evaluate_risk(message)
            risk = safety["risk_level"]

            if risk not in {"low", "elevated", "crisis"}:
                raise ValueError("Unexpected safety risk level.")

            referral_result = self.referral_agent.get_referrals(risk)
        except Exception as error:
            raise RuntimeError(
                "Safety screening or referral routing failed. "
                "Ordinary support was stopped."
            ) from error

        result = {
            "user_id": user_id,
            "session_id": session_id,
            "message": message,
            "emotion": None,
            "risk_level": risk.capitalize(),
            "support_type": None,
            "response": None,
            "referrals": referral_result["contacts"],
            "resources": [],
            "goals": [],
            "progress": None,
        }

        if risk in {"elevated", "crisis"}:
            result["response"] = (
                safety["message"]
                + "\n\n"
                + referral_result["disclaimer"]
            )

        # Crisis routing skips emotion and ordinary support.
        if risk == "crisis":
            result["support_type"] = "safety"
            return result

        # Load the emotion model only when needed.
        if self.emotion_agent is None:
            self.emotion_agent = EmotionAgent()

        emotion_result = self.emotion_agent.predict(message)
        result["emotion"] = emotion_result["emotion"]

        # CBT/ACT and Member Four's agents still need connecting.
        return result


if __name__ == "__main__":
    coordinator = CoordinatorAgent()
    intake = collect_intake()

    try:
        result = coordinator.process_message(
            message=intake["message"],
            user_id="demo-user-001",
            session_id="demo-session-001",
        )

        print(json.dumps(result, indent=2))
        print(
            "Safety and Referral agents connected. "
            "CBT/ACT and wellness/database connections are pending."
        )
    except (TypeError, ValueError, FileNotFoundError, RuntimeError) as error:
        print(f"Error: {error}")