class ACTAgent:
    """
    Educational ACT-Inspired Agent.

    Helps the user make room for difficult thoughts and feelings,
    reflect on their values, and choose meaningful actions.
    """

    def __init__(self):
        self.name = "ACT Agent"

    def respond(self, user_message):
        #Making sure that the user enetered text
        if not isinstance(user_message,str):
            return {
                "agent":self.name,
                "status": "error",
                "response": (
                    "I didn't quite get that. Could you tell me "
                    "a little about what's been going on?"
                )
            }

        message = user_message.strip()

        #Asking user to share if message is empty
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

        #Reflection exercise based on ACT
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

        return {
            "agent": self.name,
            "status": "success",
            "user_message": message,
            "response": (
                "It sounds like you have a lot on your mind right now. "
                "You don't have to figure everything out all at once, "
                "and you don't have to make every uncomfortable feeling "
                "go away before moving forward. We can take a moment "
                "to notice what's coming up for you and think about "
                "what matters to you in this situation."
            ),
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