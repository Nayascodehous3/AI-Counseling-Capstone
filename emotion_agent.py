# Loads the trained model and predicts the emotion in a new message.

from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parent
EMOTIONS = ["sadness", "joy", "love", "anger", "fear", "surprise"]


class EmotionAgent:
    def __init__(self):
        model_path = ROOT / "models" / "emotion_model.joblib"
        self.model = joblib.load(model_path)

    def predict(self, message):
        message = message.strip()

        if not message:
            raise ValueError("Please enter a message.")

        label = int(self.model.predict([message])[0])

        return {
            "message": message,
            "emotion": EMOTIONS[label]
        }


if __name__ == "__main__":
    agent = EmotionAgent()

    print("Emotion prediction demo. Type 'exit' to quit.")

    while True:
        message = input("\nEnter a message: ")

        if message.strip().lower() == "exit":
            break

        try:
            result = agent.predict(message)
            print("Predicted emotion:", result["emotion"])
        except ValueError as error:
            print(error)