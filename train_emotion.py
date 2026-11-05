import csv
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent
EMOTIONS = ["sadness", "joy", "love", "anger", "fear", "surprise"]


def read_data(filename):
    with (ROOT / "data" / filename).open(
        encoding="utf-8", newline=""
    ) as file:
        rows = list(csv.DictReader(file))

    messages = [row["text"] for row in rows]
    labels = [int(row["label"]) for row in rows]
    return messages, labels


def main():
    train_messages, train_labels = read_data("train.csv")
    validation_messages, validation_labels = read_data("validation.csv")

    model = Pipeline([
        ("text", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", LogisticRegression(
            max_iter=1000,
            random_state=42
        )),
    ])

    print(f"Training on {len(train_messages)} messages...")
    model.fit(train_messages, train_labels)

    predictions = model.predict(validation_messages)

    accuracy = accuracy_score(validation_labels, predictions)
    report = classification_report(
        validation_labels,
        predictions,
        labels=list(range(6)),
        target_names=EMOTIONS,
        zero_division=0
    )

    results = (
        f"Training messages: {len(train_messages)}\n"
        f"Validation messages: {len(validation_messages)}\n"
        f"Validation accuracy: {accuracy:.2%}\n\n"
        f"{report}"
    )
    print(results)

    models_folder = ROOT / "models"
    models_folder.mkdir(exist_ok=True)

    joblib.dump(model, models_folder / "emotion_model.joblib")
    (models_folder / "validation_results.txt").write_text(
        results, encoding="utf-8"
    )

    print("Saved model and validation results in the models folder.")


if __name__ == "__main__":
    main()

    # Trains the emotion model, checks it on validation messages, and saves the model and results.