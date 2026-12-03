
import os

from dotenv import load_dotenv
from google import genai


class ACTAgent:
    """
    Educational ACT-Inspired Agent.

    Helps users make room for difficult thoughts and feelings,
    reflect on their values, and choose meaningful actions.
    """

    def __init__(self):
        self.name = "ACT Agent"

        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")

        self.client = (
            genai.Client(api_key=api_key)
            if api_key else None
        )

    def respond(self, user_message):
        if not isinstance(user_message, str):
            return {
                "agent": self.name,
                "status": "error",
                "response": (
                    "I didn't quite get that. Could you tell me "
                    "a little about what's been going on?"
                )
            }

        message = user_message.strip()

        if not message:
            return {
                "agent": self.name,
                "status": "error",
                "response": (
                    "What's been on your mind lately? "
                    "Take your time. You can share as much or "
                    "as little as you're comfortable with."
                )
            }

        exercise = {
            "name": "Pause, Reflect, and Take a Small Step",
            "steps": [
                "Take a moment to notice what you're thinking and feeling right now.",
                "Try saying, 'I'm having the thought that...' instead of treating the thought as a fact.",
                "You don't have to push the feeling away. See if you can give yourself a little room to feel it.",
                "Think about what matters most to you in this situation.",
                "What's one small thing you could do that lines up with what matters to you?"
            ]
        }

        fallback_response = (
            "It sounds like you have a lot on your mind right now. "
            "You don't have to figure everything out all at once, "
            "and you don't have to make every uncomfortable feeling "
            "go away before moving forward. We can take a moment "
            "to notice what's coming up for you and think about "
            "what matters to you in this situation."
        )

        response = fallback_response

        if self.client:
            try:
                prompt = f"""
                You are an educational ACT-inspired support assistant.

                The user shared: {message}

                Write a natural, supportive response that:
                - Acknowledges the specific concern they shared.
                - Encourages them to notice their thoughts and feelings
                  without judging themselves.
                - Helps them consider what matters to them.
                - Suggests one small, meaningful action when appropriate.
                - Sounds warm, conversational, and human.
                - Uses 2 to 4 sentences.
                - Does not diagnose or claim to provide therapy.
                - Does not make assumptions about the user's situation.

                Only provide the response. Do not include a heading.
                """

                result = self.client.interactions.create(
                    model="gemini-3.5-flash-lite",
                    input=prompt
                )

                if result.output_text and result.output_text.strip():
                    response = result.output_text.strip()
                    print("[ACT Agent] Gemini response generated successfully.")
                else:
                    print("[ACT Agent] Using fallback: empty Gemini response.")

            except Exception as error:
                print(f"[ACT Agent] Using fallback: {type(error).__name__}")
                response = fallback_response

        else:
            print("[ACT Agent] Using fallback: Gemini client unavailable.")

        return {
            "agent": self.name,
            "status": "success",
            "user_message": message,
            "response": response,
            "exercise": exercise,
            "follow_up": (
                "What matters most to you right now, and what's one "
                "small step you feel ready to take?"
            ),
            "disclaimer": (
                "I'm here to offer educational support, not to diagnose "
                "you or replace help from a qualified mental health professional."
            )
        }
