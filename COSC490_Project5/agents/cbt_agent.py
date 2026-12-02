
import os

from dotenv import load_dotenv
from google import genai


class CBTAgent:
    """
    Educational CBT-Inspired Agent.

    Helps users reflect on stressful thoughts and
    explore different ways of looking at situations.
    """

    def __init__(self):
        self.name = "CBT Agent"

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
                "response": "Could you tell me a little about what's on your mind?"
            }

        message = user_message.strip()

        if not message:
            return {
                "agent": self.name,
                "status": "error",
                "response": "Mind sharing your concerns? You can share as much or as little as you'd like."
            }

        exercise = {
            "name": "Diving Into Thoughts",
            "steps": [
                "What happened, and what has been bothering you about it?",
                "What went through your mind when it happened?",
                "What makes that thought feel true to you?",
                "Is there anything that might point to a different way of looking at things?",
                "What is a more balanced way you could think about the situation?"
            ]
        }

        fallback_response = (
            "It sounds like this has been on your mind. "
            "Sometimes, when something stressful happens, "
            "it's easy to get caught up in one way of looking "
            "at it. We can take a moment to explore that thought "
            "together, without judging how you're feeling."
        )

        response = fallback_response

        if self.client:
            try:
                prompt = f"""
                You are an educational CBT-inspired support assistant.

                The user shared: {message}

                Write a natural, supportive response that:
                - Acknowledges the specific concern they shared.
                - Helps them reflect on their thoughts.
                - Encourages a more balanced perspective.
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
                    print("[CBT Agent] Gemini response generated successfully.")
                else:
                    print("[CBT Agent] Using fallback: empty Gemini response.")

            except Exception as error:
                print(f"[CBT Agent] Using fallback: {type(error).__name__}")
                response = fallback_response

        else:
            print("[CBT Agent] Using fallback: Gemini client unavailable.")

        return {
            "agent": self.name,
            "status": "success",
            "user_message": message,
            "response": response,
            "exercise": exercise,
            "follow_up": (
                "What makes this thought feel true, and is there "
                "anything that might help you see the situation differently?"
            ),
            "disclaimer": (
                "I'm here to offer educational support, not to diagnose "
                "you or replace help from a qualified mental health professional."
            )
        }
