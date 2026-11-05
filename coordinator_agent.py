# Connects intake and emotion prediction and returns their combined information.

from intake_agent import collect_intake
from emotion_agent import EmotionAgent


class CoordinatorAgent:
    def __init__(self):
        self.emotion_agent = EmotionAgent()

    def process_message(self, message):
        # Other agents can use this result when we connect their code.
        return self.emotion_agent.predict(message)


if __name__ == "__main__":
    coordinator = CoordinatorAgent()
    intake = collect_intake()

    result = coordinator.process_message(intake["message"])

    print("\nMessage:", result["message"])
    print("Predicted emotion:", result["emotion"])
    print("Other team agents are not connected yet.")