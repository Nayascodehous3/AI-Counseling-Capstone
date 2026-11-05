# AI-Counseling-Capstone

A classroom prototype for AI psychological counseling support.
It does not diagnose conditions or replace professional care.
Use fictional information for testing.

## Member One — Current Features

- Intake collects a nonempty message.
- Emotion Agent loads the trained model and predicts an emotion.
- Coordinator returns user/session IDs and a structured result.
- Blank and non-text messages are rejected.
- Model-loading and prediction failures produce clear errors.

## Files

- intake_agent.py — collects the message.
- emotion_agent.py — loads the model and predicts emotion.
- coordinator_agent.py — connects intake and emotion.
- models/emotion_model.joblib — saved trained model.
- prepare_data.py — prepares the training data.
- train_emotion.py — trains the emotion model.

## Run the Current Demo

From the project folder in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe coordinator_agent.py
```

This command uses the existing local virtual environment.
The saved model and its compatible dependencies must be available.

## Coordinator Interface

```python
from coordinator_agent import CoordinatorAgent

coordinator = CoordinatorAgent()

result = coordinator.process_message(
    message="I am happy today.",
    user_id="demo-user-001",
    session_id="demo-session-001",
)
```

Create the coordinator once and reuse it rather than loading
the emotion model for every message.

Inputs:
- message: required, nonempty text.
- user_id: optional identifier.
- session_id: optional identifier.

The current demo uses fictional string IDs.
Final ID types must be agreed with the database/API owner.
These IDs do not provide authentication.

## Current Response Example

```json
{
  "user_id": "demo-user-001",
  "session_id": "demo-session-001",
  "message": "I am happy today.",
  "emotion": "joy",
  "risk_level": null,
  "support_type": null,
  "response": null,
  "referrals": [],
  "resources": [],
  "goals": [],
  "progress": null
}
```

Emotion predictions can be incorrect.

Null values and empty lists are placeholders for components
that have not been connected. A null risk level means safety
has not been assessed; it does not mean Low risk.

## Errors for Integrating Code to Handle

- TypeError: message is not text.
- ValueError: message is blank.
- FileNotFoundError: saved model is missing.
- RuntimeError: model loading or prediction failed.

## Checks Completed

- Blank input rejected.
- Numeric input rejected.
- Valid message returned IDs and an emotion prediction.
- Simulated prediction failure raised a clear error
  without changing the saved model.

## Remaining Team Connections

- Member Two: CBT and ACT support.
- Member Three: safety screening and professional referrals.
- Member Four: goals, wellness resources, progress,
  SQLite storage, and FastAPI.

The current Member One demo is not yet the integrated system.

## Planned Integrated Flow

1. Receive and validate the message.
2. Run Member Three's safety screening.
3. Route Crisis results to safety/referral support,
   skipping ordinary CBT/ACT, exercises, and goal suggestions.
4. For other results, run emotion prediction and
   appropriate support, with referrals when needed.
5. Use Member Four's database functions to save the
   agreed check-in data and retrieve relevant activity.
6. Return one combined response.

The team must confirm actual agent interfaces and shared
field types before completing these connections.