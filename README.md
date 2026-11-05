# AI-Counseling-Capstone

A classroom prototype for AI psychological counseling support.
It does not diagnose conditions or replace professional care.
Use fictional information for testing.

## Member One — Current Features

- Intake collects a nonempty message.
- Coordinator accepts a message, user ID, and session ID.
- Blank and non-text messages are rejected.
- Member Three's Safety Agent screens messages before emotion prediction.
- Safety results are returned as Low, Elevated, or Crisis.
- Elevated and Crisis results include referral guidance and a disclaimer.
- Crisis routing skips emotion prediction and returns safety support.
- For Low and Elevated results, the Emotion Agent predicts an emotion.
- Coordinator returns the results in a consistent response structure.
- Model-loading and prediction failures produce clear errors.
- Safety or referral failures stop ordinary processing.

## Files

### Member One

- intake_agent.py — collects the user's message.
- emotion_agent.py — loads the trained model and predicts emotion.
- coordinator_agent.py — connects intake, safety, referrals, and emotion.
- models/emotion_model.joblib — saved trained model.
- prepare_data.py — prepares training data.
- train_emotion.py — trains the emotion model.

### Connected Member Three Files

- COSC490_Project5/agents/safety_agent.py — evaluates message risk.
- COSC490_Project5/agents/referral_agent.py — supplies professional
  referrals and a disclaimer.

The Safety and Referral files were renamed to valid Python filenames
so the coordinator can import them.

## Run the Current Demo

From the project folder in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe coordinator_agent.py
```

This command uses the existing local virtual environment.

The saved model and compatible dependencies must be available
for emotion prediction. The coordinator loads the model only
when a non-Crisis message needs emotion analysis.

A fresh clone requires a Python environment and the project's
dependencies. Complete dependency setup instructions still
need to be finalized by the team.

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

Create the coordinator once and reuse it.
The emotion model is loaded on the first non-Crisis request
and reused afterward.

### Inputs

- message: required, nonempty text.
- user_id: optional identifier.
- session_id: optional identifier.

Leading and trailing whitespace is removed from the message.

The current demo uses fictional string IDs.
Final ID types must be agreed with the database/API owner.
These IDs do not provide authentication.

## Current Response Example — Low Risk

```json
{
  "user_id": "demo-user-001",
  "session_id": "demo-session-001",
  "message": "I am happy today.",
  "emotion": "joy",
  "risk_level": "Low",
  "support_type": null,
  "response": null,
  "referrals": [],
  "resources": [],
  "goals": [],
  "progress": null
}
```

This example reflects a tested message.
Emotion predictions can be incorrect.

CBT/ACT and Member Four's wellness/database/API connections
are still pending. Their fields remain null or empty until
those components are connected.

## Current Safety Routing

The Safety Agent internally returns lowercase labels.
The coordinator converts them to Low, Elevated, or Crisis
in the combined response.

### Low

- Continues to emotion prediction.
- Returns the predicted emotion.
- No professional referrals are currently returned.
- CBT/ACT response generation is still pending.

### Elevated

- Includes a supportive safety message.
- Includes the Referral Agent's disclaimer and contacts.
- Continues to emotion prediction.
- CBT/ACT response generation is still pending.

### Crisis

- Sets support_type to "safety".
- Includes a safety message, disclaimer, and referrals.
- Returns before emotion prediction.
- Leaves emotion as null.
- Does not proceed to ordinary support or goal suggestions.

CBT/ACT and wellness agents are not yet connected, so their
Crisis bypass must also be verified after integration.

## Errors for Integrating Code to Handle

- TypeError: the message is not text.
- ValueError: the message is blank.
- FileNotFoundError: the saved emotion model is missing.
- RuntimeError: model loading or emotion prediction failed.
- RuntimeError: safety screening or referral routing failed;
  ordinary processing was stopped.

The terminal demo catches these errors and prints a message.
Future API integration must translate them into appropriate
API responses.

## Checks Completed

### Input Validation

- Blank input was rejected.
- Numeric input was rejected.
- Valid text continued through the coordinator.

### Emotion Prediction

- Valid messages returned user/session IDs and emotion predictions.
- A simulated prediction failure raised a clear error.
- The simulation did not change the saved model.

### Safety and Referral Integration

- Safety and Referral imports succeeded.
- A Low-risk example returned Low and an emotion prediction.
- An Elevated example returned a safety message,
  disclaimer, referrals, and an emotion prediction.
- A Crisis example returned safety support and referrals
  with emotion prediction skipped.

These checks demonstrate specific prototype behaviors.
They do not establish clinical accuracy or cover every failure case.

## Limitations

- Safety detection currently uses keyword rules.
- Keyword rules can misclassify negation, quoted statements,
  fictional examples, and other contexts.
- Emotion prediction is not a mental health diagnosis.
- Referral coverage and suitability must be verified by
  Member Three for the intended user location and concern.
- The current workflow does not yet save check-ins or
  generate CBT/ACT responses.
- The complete team system has not yet been tested end to end.

## Remaining Team Connections

### Member Two — CBT and ACT

- Agree on the callable agent interfaces.
- Connect support generation to the coordinator.
- Agree on CBT-versus-ACT selection.
- Preserve safety routing and the Crisis bypass.
- Test normal responses and API failures.

### Member Four — Wellness Agents and Backend

- Connect Goal, Resource, and Progress agents.
- Connect the coordinator to the existing FastAPI application.
- Save emotional check-ins through the existing database layer.
- Match activity to the correct user and session.
- Prevent duplicate check-in saves.
- Retrieve goals and progress from stored activity.

### Shared Integration Work

- Confirm common field names, ID types, and output formats.
- Use one shared FastAPI application and database layer.
- Test the full connected workflow.
- Verify that Crisis requests bypass ordinary support
  and goal suggestions after all agents are connected.
- Update documentation and screenshots as integration progresses.

## Planned Complete Workflow

1. Receive and validate the message.
2. Run Member Three's safety screening.
3. Route Crisis results to safety/referral support,
   skipping ordinary CBT/ACT, exercises, and goal suggestions.
4. For other results, predict emotion and generate
   appropriate CBT/ACT support.
5. Include professional referrals for Elevated results.
6. Retrieve relevant wellness resources, goals, or progress.
7. Save the agreed check-in data through Member Four's
   database functions.
8. Return one combined response.

Steps involving CBT/ACT, wellness agents, database storage,
and FastAPI remain pending integration.

## Progress Presentation Evidence

Screenshots collected or planned include:

- Structured coordinator output with user/session IDs.
- Input validation results.
- Simulated emotion prediction failure.
- Integrated Low-risk result.
- Integrated Elevated-risk result.
- Integrated Crisis-routing result.

Screenshots should use fictional data and hide credentials.
Label evidence accurately as standalone or integrated.