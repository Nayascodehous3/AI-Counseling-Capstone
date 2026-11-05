# Loads the trained model and predicts the emotion in a new message.

from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parent
EMOTIONS = ["sadness", "joy", "love", "anger", "fear", "surprise"]


class EmotionAgent:
    def __init__(self):
        model_path = ROOT / "models" / "emotion_model.joblib"

        if not model_path.is_file():
            raise FileNotFoundError(
                f"Emotion model not found: {model_path}"
            )

        try:
            self.model = joblib.load(model_path)
        except Exception as error:
            raise RuntimeError(
                "Could not load the emotion model."
            ) from error

        if not callable(getattr(self.model, "predict", None)):
            raise RuntimeError(
                "The loaded emotion model has no prediction method."
            )

    def predict(self, message):
        if not isinstance(message, str):
            raise TypeError("Message must be text.")

        message = message.strip()

        if not message:
            raise ValueError("Please enter a message.")

        try:
            prediction = self.model.predict([message])
            raw_label = prediction[0]
            label = int(raw_label)

            if raw_label != label or not 0 <= label < len(EMOTIONS):
                raise ValueError("Invalid emotion label.")

        except Exception as error:
            raise RuntimeError(
                "Emotion prediction failed. No emotion was returned."
            ) from error

        return {
            "message": message,
            "emotion": EMOTIONS[label],
        }


if __name__ == "__main__":
    try:
        agent = EmotionAgent()
    except (FileNotFoundError, RuntimeError) as error:
        print(f"Startup error: {error}")
        raise SystemExit(1)

    print("Emotion prediction demo. Type 'exit' to quit.")

    while True:
        message = input("\nEnter a message: ")

        if message.strip().lower() == "exit":
            break

        try:
            result = agent.predict(message)
            print("Predicted emotion:", result["emotion"])
        except (TypeError, ValueError, RuntimeError) as error:
            print(f"Error: {error}")