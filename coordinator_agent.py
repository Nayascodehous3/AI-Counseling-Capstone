# Connects intake, safety, referrals, emotion, CBT/ACT, and wellness.

import json

from wellness_bridge import add_wellness_data
from intake_agent import collect_intake
from emotion_agent import EmotionAgent
from COSC490_Project5.agents.safety_agent import SafetyAgent
from COSC490_Project5.agents.referral_agent import ReferralAgent
from COSC490_Project5.agents.cbt_agent import CBTAgent
from COSC490_Project5.agents.act_agent import ACTAgent


class CoordinatorAgent:
    def __init__(self):
        self.safety_agent = SafetyAgent()
        self.referral_agent = ReferralAgent()
        self.cbt_agent = CBTAgent()
        self.act_agent = ACTAgent()
        self.emotion_agent = None

    def process_message(
        self,
        message,
        user_id=None,
        session_id=None,
        support_type="CBT",
        include_wellness=False,
        concern=None,
    ):
        if not isinstance(message, str):
            raise TypeError("Message must be text.")

        message = message.strip()

        if not message:
            raise ValueError("Please enter a message.")

        # Safety screening comes before ordinary support.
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

        # Crisis requests skip emotion, CBT/ACT, and wellness.
        if risk == "crisis":
            result["support_type"] = "safety"
            result["response"] = (
                safety["message"]
                + "\n\n"
                + referral_result["disclaimer"]
            )
            return result

        if not isinstance(support_type, str):
            raise TypeError("Support type must be text.")

        selected_support = support_type.strip().upper()

        if selected_support not in {"CBT", "ACT"}:
            raise ValueError("Support type must be CBT or ACT.")

        # Load the emotion model only when needed.
        if self.emotion_agent is None:
            self.emotion_agent = EmotionAgent()

        emotion_result = self.emotion_agent.predict(message)
        result["emotion"] = emotion_result["emotion"]

        agent = (
            self.cbt_agent
            if selected_support == "CBT"
            else self.act_agent
        )

        try:
            support = agent.respond(message)

            if support.get("status") != "success":
                raise ValueError("Support agent reported an error.")

            support_text = support["response"]

            if not isinstance(support_text, str) or not support_text.strip():
                raise ValueError("Support agent returned no response.")

            response_parts = []

            if risk == "elevated":
                response_parts.append(safety["message"])

            response_parts.append(support_text)

            # Reflection exercises are included for Low-risk results.
            if risk == "low":
                exercise = support.get("exercise")

                if exercise:
                    exercise_lines = [exercise["name"]]

                    for number, step in enumerate(
                        exercise["steps"], start=1
                    ):
                        exercise_lines.append(f"{number}. {step}")

                    response_parts.append("\n".join(exercise_lines))

                if support.get("follow_up"):
                    response_parts.append(support["follow_up"])

            response_parts.append(
                support.get("disclaimer")
                or referral_result["disclaimer"]
            )

            result["support_type"] = selected_support
            result["response"] = "\n\n".join(response_parts)

        except Exception as error:
            raise RuntimeError(
                f"{selected_support} support generation failed."
            ) from error

        # Optional database and wellness integration.
        if include_wellness:
            result = add_wellness_data(result, concern)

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
            "Safety, Referral, and basic CBT/ACT agents connected. "
            "Wellness storage is optional and disabled in this terminal demo. "
            "AI API and FastAPI chat integration remain pending."
        )

    except (TypeError, ValueError, FileNotFoundError, RuntimeError) as error:
        print(f"Error: {error}")