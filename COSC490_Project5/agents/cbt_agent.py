class CBTAgent:
    """
    Educational CBT-Inspired Agent.

    Helps the user reflect on stressful thoughts and
    explore other ways of looking at a situation.
    """
     
    def __init__(self):
        self.name = "CBT Agent"

    def respond(self, user_message):
        #Making sure the user entered text
        if not isinstance(user_message,str):
            return {
                "agent":self.name,
                "status": "error",
                "response": "Could you tell me a little about what's on your mind?"
            }

        message = user_message.strip()
        #Asking user to share if message is empty
        if not message:
            return {
                "agent": self.name,
                "status": "error",
                "response": "Mind sharing your concerns?You can share as much or as little as you'd like."
            }

        #Thought Reflection Exercise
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

        return {
            "agent": self.name,
            "status": "success",
            "user_message": message,
            "response": (
                "It sounds like this has been on your mind. "
                "Sometimes, when something stressful happens, "
                "it's easy to get caught up in one way of looking "
                "at it. We can take a moment to explore that thought "
                "together, without judging how you're feeling."
            ),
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