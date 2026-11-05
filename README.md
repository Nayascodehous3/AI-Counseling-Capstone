# AI-Counseling-Capstone

A classroom prototype for AI psychological counseling support.
It does not diagnose conditions or replace professional care.
Use fictional information for testing.

## Current Project Status

The coordinator connects the team's existing intake, emotion,
safety, referral, CBT/ACT, wellness, and database components.

The integrated workflow is accessible through POST /api/chat
in the existing FastAPI application.

CBT and ACT currently return fixed educational responses.
Member Two's AI API upgrade remains pending.

## Member Responsibilities

- Member One: intake, emotion prediction, coordinator, and integration.
- Member Two: CBT and ACT support agents and AI API integration.
- Member Three: safety screening and professional referrals.
- Member Four: goals, wellness resources, progress, SQLite,
  check-in storage, and existing wellness API endpoints.

## Connected Features

- Intake collects a nonempty message.
- Coordinator validates text and removes surrounding whitespace.
- Safety screening runs before emotion or ordinary support.
- Risk levels are returned as Low, Elevated, or Crisis.
- Low and Elevated messages receive emotion prediction
  and the selected CBT or ACT response.
- Low-risk responses include the agent's reflection exercise
  and follow-up question.
- Elevated responses include safety guidance and referrals;
  the coordinator omits the CBT/ACT reflection exercise.
- Crisis responses return safety guidance and referrals,
  bypassing emotion, CBT/ACT, and wellness/database additions.
- Optional wellness integration retrieves goals and resources,
  saves predicted emotions as check-ins, and retrieves progress.
- The chat API enables wellness integration for non-Crisis requests.
- The API verifies that the supplied session belongs to the user.

## Important Files

### Intake, Emotion, and Coordination

- intake_agent.py — terminal message collection.
- emotion_agent.py — model loading and emotion prediction.
- coordinator_agent.py — safety routing and agent coordination.
- wellness_bridge.py — wellness retrieval and check-in storage.
- models/emotion_model.joblib — saved emotion model.
- prepare_data.py — training-data preparation.
- train_emotion.py — emotion-model training.

### CBT, ACT, Safety, and Referral

Located in COSC490_Project5/agents:

- cbt_agent.py
- act_agent.py
- safety_agent.py
- referral_agent.py

The Safety and Referral files use valid Python filenames
so they can be imported by the coordinator.

### Wellness Agents

Located in agents:

- goal_agent.py — creates, retrieves, and completes goals.
- resource_agent.py — recommends general wellness resources.
- progress_agent.py — summarizes recorded activity.

### Database and API

- database/database.py — connection and table initialization.
- database/checkins.py — check-in storage and retrieval.
- database/exercises.py — exercise-completion records.
- api/member4_routes.py — existing wellness endpoints.
- main.py — shared FastAPI application and integrated chat route.

## Environment and Dependencies

The commands below are for Windows PowerShell, run from
the main AI-Counseling-Capstone folder.

If the existing .venv works, keep using it.

For a fresh environment:

```powershell
py -m venv .venv
```

Install the core runtime dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install fastapi "uvicorn[standard]" joblib scikit-learn
```

The saved model must be available at:

```text
models/emotion_model.joblib
```

Use dependency versions compatible with the trained model.
The team still needs to finalize and record tested dependency
versions and any additional training dependencies.

The current fixed CBT/ACT agents do not require an AI API key.
Future API credentials must be stored outside source control.

## Run the Terminal Demo

```powershell
.\.venv\Scripts\python.exe coordinator_agent.py
```

The terminal demo uses fictional string identifiers and leaves
wellness/database integration disabled.

It demonstrates safety, emotion prediction, and basic CBT support.
Crisis inputs return before ordinary support.

## Initialize the Database

```powershell
.\.venv\Scripts\python.exe -m database.database
```

This creates missing tables without intentionally deleting
existing records.

Tables include:

- users
- sessions
- emotional_checkins
- goals
- completed_exercises

The database is stored locally at database/counseling.db.

## Prepare a Fictional Demo User and Session

Run this entire block in PowerShell:

```powershell
@'
from database.database import initialize_database, get_connection

initialize_database()
connection = get_connection()

try:
    connection.execute(
        "INSERT OR IGNORE INTO users (username) VALUES (?)",
        ("integration_demo_user",),
    )

    user_id = connection.execute(
        "SELECT id FROM users WHERE username = ?",
        ("integration_demo_user",),
    ).fetchone()[0]

    session = connection.execute(
        "SELECT id FROM sessions WHERE user_id = ? ORDER BY id DESC LIMIT 1",
        (user_id,),
    ).fetchone()

    if session is None:
        cursor = connection.execute(
            "INSERT INTO sessions (user_id) VALUES (?)",
            (user_id,),
        )
        session_id = cursor.lastrowid
    else:
        session_id = session[0]

    connection.commit()

    print("Demo user ID:", user_id)
    print("Demo session ID:", session_id)

finally:
    connection.close()
'@ | .\.venv\Scripts\python.exe -
```

Use the IDs printed on your own computer.
Do not assume they will always be 1.

User/session IDs establish record relationships.
They do not authenticate a caller.

## Run the API

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Leave the server terminal running while testing.
Press Ctrl+C in that terminal to stop it.

## Integrated Chat Endpoint

```text
POST /api/chat
```

Example request using the IDs created in the tested local database:

```json
{
  "user_id": 1,
  "session_id": 1,
  "message": "I am worried about my exam.",
  "support_type": "CBT",
  "concern": "stress"
}
```

Replace the IDs with valid values from your database.

### Request Fields

- user_id: required positive integer.
- session_id: required positive integer belonging to that user.
- message: required text, 1–5000 characters;
  whitespace-only messages are rejected by the coordinator.
- support_type: CBT or ACT; defaults to CBT.
- concern: optional wellness topic.

Supported resource topics include stress, anxiety, sleep,
overwhelmed, and focus. Other topics receive a general resource.
Omitting concern skips resource lookup.

CBT is the current default. Explicit ACT selection is supported.
This is a prototype selection rule, not a clinical recommendation.

### Response Fields

- user_id
- session_id
- message
- emotion
- risk_level
- support_type
- response
- referrals
- resources
- goals
- progress

The response text contains the support agent's exercise and
follow-up when included; these are not separate response fields.

Predictions and database activity vary by message and local records.

## Coordinator Interface

```python
from coordinator_agent import CoordinatorAgent

coordinator = CoordinatorAgent()

result = coordinator.process_message(
    message="I am worried about my exam.",
    user_id=1,
    session_id=1,
    support_type="ACT",
    include_wellness=True,
    concern="stress",
)
```

Reuse the coordinator rather than recreating it for every request.
The emotion model loads on the first non-Crisis message
and is reused afterward.

### Optional Wellness Integration

include_wellness defaults to False.

When enabled for a non-Crisis request:

1. Validate integer IDs and session ownership.
2. Retrieve the user's goals.
3. Retrieve a resource if a concern was supplied.
4. Save the predicted emotion as a check-in.
5. Retrieve updated progress.
6. Add wellness results to the combined response.

The current chat route enables this option automatically.

The coordinator's early Crisis return skips the wellness bridge.
The API separately validates session ownership before calling
the coordinator, including for Crisis requests.

## Safety Routing

### Low

- Predict emotion.
- Generate the selected fixed CBT/ACT response.
- Include its reflection exercise, follow-up, and disclaimer.
- Add wellness/database results when enabled.

### Elevated

- Include safety guidance and professional referrals.
- Predict emotion.
- Include the selected brief CBT/ACT response and disclaimer.
- Omit the CBT/ACT reflection exercise and follow-up.
- Add wellness/database results when enabled.

### Crisis

- Set support_type to safety.
- Return safety guidance, disclaimer, and referrals.
- Leave emotion and progress null.
- Leave resources and goals empty.
- Skip CBT/ACT, emotion prediction, and check-in saving.

Safety labels are lowercase inside Member Three's agent
and capitalized in the combined response.

## Check-In Storage Behavior

Check-ins store the predicted emotion in the mood field.
This is a model prediction, not a user-confirmed mood or diagnosis.

The database function verifies session ownership.

Repeated occurrences of the same mood for the same user
and session reuse the existing check-in record.
The count therefore does not represent total chat messages.

The current implementation performs a duplicate lookup before
insertion. Concurrent duplicate-write protection still needs review.

## Goals and Progress

Goals are created or completed through explicit goal operations.
The coordinator does not automatically create goals from messages.

Progress includes:

- Total goals
- Active goals
- Completed goals
- Goal completion percentage
- Emotional check-in count
- Completed exercise count

Displaying a reflection exercise does not mark it completed.
Exercise completion has a separate recording endpoint.

Activity counts and goal completion do not measure
mental health improvement.

## Existing Wellness Endpoints

Under /api/member4:

- POST /goals
- GET /goals/{user_id}
- PATCH /goals/{user_id}/{goal_id}/complete
- GET /resources/{concern}
- GET /progress/{user_id}
- POST /checkins
- GET /checkins/{user_id}
- POST /exercises
- GET /exercises/{user_id}

Some goal, resource, and progress routes also remain available
at the root level in main.py for compatibility.
The team should agree on a canonical route set.

## Error Handling

Agent/coordinator errors include:

- TypeError for non-text input.
- ValueError for blank text or invalid options.
- FileNotFoundError for a missing model.
- RuntimeError for model, support, safety, referral,
  or reported check-in storage failures.

The chat API currently maps:

- Invalid request schema: 422.
- Coordinator TypeError/ValueError: 400.
- Missing or mismatched user/session record: 404.
- FileNotFoundError/RuntimeError: 503.

Some unexpected database exceptions are not explicitly mapped
and may return 500. More complete database error handling remains work.

## Checks Completed

### Validation and Emotion

- Blank input rejected.
- Numeric input rejected.
- Valid messages returned IDs and emotion predictions.
- Simulated prediction failure produced a clear error
  without changing the saved model.

### Agent Integration

- Low, Elevated, and Crisis routing tested in the coordinator.
- CBT response and reflection exercise returned.
- Explicit ACT selection returned its response and exercise.
- Mock-based Crisis test confirmed CBT, ACT, and emotion
  were not called.

### Database and Wellness

- Fictional demo user and session created.
- Predicted emotion saved and retrieved from SQLite.
- Repeated matching mood/session reused the check-in.
- Goal created and retrieved through the coordinator.
- Goal completion updated progress to one completed goal
  and 100% goal completion in the tested database.
- Wellness resource and progress appeared in combined output.

### FastAPI

- Application started successfully.
- Low-risk integrated chat returned HTTP 200 with CBT,
  emotion, resource, goal, and progress data.
- Crisis request returned safety routing without ordinary
  support or wellness additions.
- Nonexistent session returned HTTP 404 with
  "Session not found for this user."

These checks cover demonstrated examples.
They are not exhaustive testing or clinical validation.

## Remaining Work and Limitations

- Member Two's AI API integration and API-failure tests.
- Team confirmation of CBT-versus-ACT selection behavior.
- Keyword safety detection can misclassify negation,
  quotations, fictional examples, and other contexts.
- Emotion predictions can be incorrect.
- Member Three must verify referral suitability and geographic coverage.
- Authentication and authorization are not implemented by
  merely checking supplied user/session IDs.
- Database setup currently uses a developer-created demo
  user/session rather than a complete account/session flow.
- Check-in saving and the overall response are not one atomic
  transaction: a later failure may occur after a check-in is saved.
- Broader database, concurrency, and failure-path testing.
- Finalize reproducible dependency versions and setup.
- Confirm user-interface ownership and requirements.
- Review and merge branch changes into main.
- Complete presentation and final project documentation.

## Progress Presentation Evidence

Use readable screenshots showing:

- Coordinator response structure and input validation.
- Simulated emotion prediction failure.
- Integrated Low, Elevated, and Crisis routing.
- CBT and ACT responses.
- Mock-based Crisis bypass test.
- Combined wellness/database output.
- Saved check-in retrieved from SQLite.
- Goal retrieval and goal completion progress.
- Successful integrated chat API response.
- Crisis routing through FastAPI.
- Invalid session rejection.

Use fictional data, hide credentials, and distinguish actual
server responses from documentation examples.