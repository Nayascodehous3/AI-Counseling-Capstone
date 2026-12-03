
# MindSpace

## Multi-Agent AI Psychological Counseling Support System

Morgan State University  
COSC 490 — Senior Capstone  
Computer Science

---

## Project Overview

MindSpace is a multi-agent AI wellness support application designed to provide educational emotional support, structured coping exercises, wellness resources, goal setting, and progress tracking.

The application integrates ten specialized agents through a central coordinator. It combines artificial intelligence, machine learning, REST API development, database management, and an interactive web interface.

MindSpace is an educational classroom prototype. It does not diagnose mental health conditions, provide professional therapy, or replace licensed mental health professionals or emergency services.

Only fictional information should be used during development, testing, and demonstrations.

---

## Project Objectives

- Develop a functional multi-agent AI support system.
- Integrate specialized agents through a central coordinator.
- Generate educational responses using Google Gemini.
- Identify emotional cues using machine learning.
- Implement safety screening and referral workflows.
- Provide educational CBT and ACT exercises.
- Allow users to create and complete wellness goals.
- Provide relevant educational wellness resources.
- Track recorded wellness activities.
- Maintain persistent database storage.
- Develop an accessible and user-friendly web interface.
- Demonstrate software engineering, testing, and team collaboration.

---

## Key Features

### Wellness Dashboard

The dashboard summarizes recorded wellness activities, including:

- Active goals
- Completed goals
- Emotional check-ins
- Completed exercises
- Goal completion percentage

### AI Wellness Assistant

Users can interact with the educational wellness assistant through a conversational interface.

The assistant supports:

- CBT-inspired educational responses
- ACT-inspired educational responses
- Gemini-generated responses
- Emotion classification
- Safety screening
- Professional support referrals
- Relevant wellness resources

The CBT and ACT agents include predefined educational fallback responses when Gemini is unavailable.

### Goal Management

Users can:

- Create wellness goals.
- View active and completed goals.
- Mark goals as completed.
- Track goal completion percentages.

### Emotional Check-ins

Users can record emotional check-ins and review previous entries.

The integrated conversation workflow also supports storing model-predicted emotions.

Predicted emotions are not clinical assessments or user-confirmed emotional states.

### Wellness Resources

The Resource Agent provides educational recommendations related to:

- Stress
- Anxiety
- Sleep
- Feeling overwhelmed
- Focus
- General wellness

### Progress Tracking

The Progress-Tracking Agent summarizes recorded activities and calculates goal completion statistics.

These statistics measure recorded activities, not mental health improvement.

### Safety and Referral Support

The Safety and Referral Agents identify potential safety concerns and provide appropriate support information.

The intended Crisis workflow bypasses ordinary CBT and ACT responses, emotion prediction, and routine wellness additions.

The safety system is not clinically validated.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python |
| API Framework | FastAPI |
| Application Server | Uvicorn |
| Generative AI | Google Gemini |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas |
| Model Storage | Joblib |
| Database | SQLite |
| API Validation | Pydantic |
| API Documentation | Swagger UI |
| Automated Testing | Pytest |
| HTTP Testing | HTTPX |
| Environment Configuration | Python-dotenv |
| Version Control | Git |
| Repository Hosting | GitHub |
| Development Environment | Visual Studio Code |

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[MindSpace Frontend]
    B --> C[FastAPI Backend]
    C --> D[Coordinator Agent]

    D --> E[Intake and Input Validation]
    E --> F[Safety Agent]

    F --> G{Risk Classification}

    G -->|Crisis| H[Referral Agent]
    H --> I[Crisis Support Response]

    G -->|Low or Elevated| J[Emotion Agent]
    J --> K[Support Selection]

    K --> L[CBT Agent]
    K --> M[ACT Agent]

    L --> N[Gemini or Educational Fallback]
    M --> N

    N --> O[Wellness Integration]

    O --> P[Goal-Setting Agent]
    O --> Q[Resource Agent]
    O --> R[Progress-Tracking Agent]

    P --> S[(SQLite Database)]
    R --> S

    O --> T[Combined Response]
    I --> T
    T --> B
```

The Coordinator Agent manages communication between the specialized agents.

Safety screening occurs before ordinary emotional support processing.

Elevated-risk responses include safety guidance and referrals. The coordinator omits routine reflection exercises and follow-up questions for these responses.

---

## Specialized Agents

| Agent | Responsibility |
|---|---|
| Coordinator Agent | Manages communication, validation, and agent routing |
| Intake Agent | Collects initial user messages |
| Emotion Agent | Predicts emotional categories from text |
| CBT Agent | Provides CBT-inspired educational support |
| ACT Agent | Provides ACT-inspired educational support |
| Safety Agent | Screens messages for potential safety concerns |
| Referral Agent | Provides professional and crisis support information |
| Goal-Setting Agent | Creates, retrieves, and completes wellness goals |
| Resource Agent | Recommends educational wellness resources |
| Progress-Tracking Agent | Calculates recorded wellness activity statistics |

---

## Team Contributions

### Member One

- Coordinator Agent development
- Intake Agent development
- Emotion Agent development
- Machine learning model development
- Emotion classification
- Agent coordination
- Backend integration
- Input validation

### Member Two

- CBT Agent development
- ACT Agent development
- Educational coping exercises
- Gemini API integration
- Educational fallback responses
- AI response generation

### Member Three

- Safety Agent development
- Referral Agent development
- Risk classification
- Crisis response workflows
- Professional support recommendations
- Safety integration

### Member Four — Anaya Efferson

- Goal-Setting Agent development
- Resource Agent development
- Progress-Tracking Agent development
- SQLite database development
- Database table creation
- Database relationships
- Database validation
- Goal creation and completion functionality
- Emotional check-in storage
- Completed exercise tracking
- Wellness REST API development
- MindSpace frontend development
- Interactive dashboard development
- Frontend navigation
- Frontend and backend integration
- Automatic demonstration user configuration
- API connection testing
- Software debugging
- System integration testing
- Project documentation

All team members contribute to system integration, testing, troubleshooting, documentation, and the final presentation.

---

## Project Structure

```text
AI-Counseling-Capstone/
│
├── agents/
│   ├── __init__.py
│   ├── goal_agent.py
│   ├── resource_agent.py
│   └── progress_agent.py
│
├── api/
│   ├── __init__.py
│   └── member4_routes.py
│
├── COSC490_Project5/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── act_agent.py
│   │   ├── cbt_agent.py
│   │   ├── safety_agent.py
│   │   └── referral_agent.py
│   ├── demo.py
│   └── test_agents.py
│
├── data/
│
├── database/
│   ├── __init__.py
│   ├── database.py
│   ├── checkins.py
│   ├── exercises.py
│   └── counseling.db
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models/
│   ├── emotion_model.joblib
│   └── validation_results.txt
│
├── tests/
│   ├── test_database.py
│   ├── test_goal_agent.py
│   ├── test_resource_agent.py
│   ├── test_progress_agent.py
│   ├── test_checkins.py
│   ├── test_exercises.py
│   └── test_final_integration.py
│
├── coordinator_agent.py
├── emotion_agent.py
├── intake_agent.py
├── wellness_bridge.py
├── prepare_data.py
├── train_emotion.py
├── create_demo_user.py
├── verify_gemini.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

The local SQLite database and actual .env file are excluded from version control.

---

## Database Design

MindSpace uses SQLite for persistent local data storage.

The database contains five primary tables.

### Users

Stores demonstration user records.

| Field | Purpose |
|---|---|
| id | Primary key |
| username | Unique username |
| created_at | Record creation timestamp |

### Sessions

Stores user session information.

| Field | Purpose |
|---|---|
| id | Primary key |
| user_id | Foreign key referencing users |
| started_at | Session creation timestamp |

### Emotional Check-ins

Stores recorded emotional information.

| Field | Purpose |
|---|---|
| id | Primary key |
| user_id | Associated user |
| session_id | Associated session |
| mood | Recorded or predicted emotional category |
| created_at | Record creation timestamp |

### Goals

Stores wellness goals.

| Field | Purpose |
|---|---|
| id | Primary key |
| user_id | Associated user |
| description | Goal description |
| status | Active or completed |
| created_at | Goal creation timestamp |

### Completed Exercises

Stores completed educational wellness exercises.

| Field | Purpose |
|---|---|
| id | Primary key |
| user_id | Associated user |
| exercise_name | Name of completed exercise |
| completed_at | Completion timestamp |

### Database Relationships

```mermaid
erDiagram
    USERS ||--o{ SESSIONS : has
    USERS ||--o{ GOALS : creates
    USERS ||--o{ EMOTIONAL_CHECKINS : records
    USERS ||--o{ COMPLETED_EXERCISES : completes
    SESSIONS o|--o{ EMOTIONAL_CHECKINS : contains
```

The database enables foreign key enforcement and validates session ownership for integrated conversation requests.

---

## Installation and Setup

### Prerequisites

- Python
- Git
- Visual Studio Code or another code editor
- Internet access for Gemini-generated responses
- A valid Gemini API key for live AI generation

The development environment has used Python 3.14.

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Nayascodehous3/AI-Counseling-Capstone.git
```

Navigate into the project:

```powershell
cd AI-Counseling-Capstone
```

Before the final pull request is merged, the integrated frontend and Gemini updates are available on the feature/final-system-testing branch.

```powershell
git switch feature/final-system-testing
```

After the changes are merged, the main branch should contain the integrated application.

### Step 2: Create a Virtual Environment

```powershell
py -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation is unavailable, use the virtual environment's Python executable directly.

### Step 4: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

Verify the installed dependencies:

```powershell
python -m pip check
```

The machine learning dependencies must remain compatible with the saved emotion classification model.

### Step 5: Configure Gemini

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Open .env and enter your Gemini API key:

```text
GEMINI_API_KEY=your_actual_api_key
```

Never upload or commit the actual API key to GitHub.

When Gemini is unavailable, the CBT and ACT agents can return predefined educational fallback responses.

### Step 6: Verify the Gemini Connection

```powershell
python verify_gemini.py
```

A successful connection should return a Gemini-generated verification response.

This verification requires a valid API key, network access, and access to the configured Gemini model.

### Step 7: Initialize the Database

```powershell
python -m database.database
```

This creates missing database tables without intentionally deleting existing records.

### Step 8: Start the Application

```powershell
python -m uvicorn main:app --reload
```

Leave the terminal running while using MindSpace.

Press Ctrl+C to stop the application.

---

## Application URLs

| Interface | URL |
|---|---|
| MindSpace Dashboard | http://127.0.0.1:8000/mindspace |
| Backend Connection | http://127.0.0.1:8000/ |
| Swagger Documentation | http://127.0.0.1:8000/docs |
| OpenAPI Schema | http://127.0.0.1:8000/openapi.json |

---

## Automatic Demonstration User Setup

MindSpace uses a local demonstration account named:

```text
mindspace_demo
```

When the frontend initializes, it requests:

```text
POST /api/demo/setup
```

The endpoint is designed to:

1. Create the demonstration user if necessary.
2. Retrieve the demonstration user ID.
3. Retrieve an existing session or create one.
4. Return the user and session IDs to the frontend.
5. Allow the dashboard to load the corresponding records.

This removes the need for hardcoded user and session IDs.

Example response:

```json
{
  "user_id": 1,
  "session_id": 1,
  "username": "mindspace_demo",
  "status": "success"
}
```

Actual IDs vary depending on the local database.

The setup endpoint is intended only for controlled local demonstrations. It does not provide authentication or secure account management.

---

## Integrated Chat API

### Endpoint

```text
POST /api/chat
```

### Example Request

```json
{
  "user_id": 1,
  "session_id": 1,
  "message": "I am worried about my upcoming exams.",
  "support_type": "CBT",
  "concern": "stress"
}
```

Replace the example IDs with valid values from your demonstration database.

### Request Fields

| Field | Description |
|---|---|
| user_id | Required positive integer |
| session_id | Required positive integer belonging to the user |
| message | Required message containing 1–5000 characters |
| support_type | CBT or ACT; defaults to CBT |
| concern | Optional wellness resource topic |

Whitespace-only messages are rejected by the coordinator.

### Response Fields

The integrated response may include:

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

The response text contains educational exercises and follow-up questions when appropriate.

Response content depends on the selected agent, safety classification, Gemini availability, emotion prediction, and local database records.

---

## Wellness API Endpoints

### Goal Management

| Method | Endpoint |
|---|---|
| POST | /api/member4/goals |
| GET | /api/member4/goals/{user_id} |
| PATCH | /api/member4/goals/{user_id}/{goal_id}/complete |

### Resource Recommendations

| Method | Endpoint |
|---|---|
| GET | /api/member4/resources/{concern} |

### Progress Tracking

| Method | Endpoint |
|---|---|
| GET | /api/member4/progress/{user_id} |

### Emotional Check-ins

| Method | Endpoint |
|---|---|
| POST | /api/member4/checkins |
| GET | /api/member4/checkins/{user_id} |

### Completed Exercises

| Method | Endpoint |
|---|---|
| POST | /api/member4/exercises |
| GET | /api/member4/exercises/{user_id} |

### Demonstration Setup

| Method | Endpoint |
|---|---|
| POST | /api/demo/setup |

### Integrated Conversation

| Method | Endpoint |
|---|---|
| POST | /api/chat |

Some goal, resource, and progress endpoints also remain available at the root level for compatibility with earlier implementations.

---

## Coordinator Agent

The Coordinator Agent manages the combined workflow.

Example:

```python
from coordinator_agent import CoordinatorAgent

coordinator = CoordinatorAgent()

result = coordinator.process_message(
    message="I am worried about my exam.",
    user_id=1,
    session_id=1,
    support_type="ACT",
    include_wellness=True,
    concern="stress"
)

print(result)
```

Use valid demonstration user and session IDs.

The coordinator should be reused rather than recreated for every request.

The emotion model loads when needed and is reused for subsequent predictions.

### Optional Wellness Integration

When wellness integration is enabled for a non-Crisis request, the system:

1. Validates user and session identifiers.
2. Verifies session ownership.
3. Retrieves existing wellness goals.
4. Retrieves a resource when a concern is supplied.
5. Saves a model-predicted emotion when available.
6. Retrieves updated progress statistics.
7. Adds wellness information to the combined response.

The integrated chat API enables wellness integration automatically.

---

## Gemini AI Integration

The CBT and ACT agents use Google Gemini to generate educational responses.

The configured model is:

```text
gemini-3.5-flash-lite
```

The agents use structured prompts intended to encourage supportive, relevant, and non-diagnostic responses.

### Gemini Response Workflow

1. Receive the validated message.
2. Construct the educational support prompt.
3. Submit the prompt to Gemini.
4. Retrieve the generated response.
5. Return the response to the coordinator.

### Fallback Behavior

If Gemini is unavailable, returns an empty response, or encounters an API error, the agents return predefined educational responses.

Diagnostic messages distinguish successful Gemini generation from fallback behavior without intentionally printing API credentials.

Model availability, API quotas, and network conditions may affect live AI generation.

---

## Emotion Classification

The Emotion Agent uses a trained machine learning model stored at:

```text
models/emotion_model.joblib
```

Important machine learning files include:

- prepare_data.py
- train_emotion.py
- emotion_agent.py
- models/emotion_model.joblib
- models/validation_results.txt

The model predicts emotional categories from user-provided text.

Emotion predictions may be inaccurate, particularly when messages contain ambiguous language, multiple emotions, sarcasm, or unfamiliar wording.

Emotion predictions are not diagnoses and should not override safety screening.

---

## Safety Routing

The system uses three risk classifications.

### Low Risk

The intended workflow includes:

- Emotion prediction
- Selected CBT or ACT response
- Educational reflection exercise
- Follow-up question
- Disclaimer
- Wellness resources when requested
- Progress information

### Elevated Risk

The intended workflow includes:

- Safety guidance
- Professional support referrals
- Emotion prediction
- Brief CBT or ACT educational response
- Disclaimer
- Wellness information when enabled

Routine reflection exercises and follow-up questions are omitted.

### Crisis Risk

The intended workflow includes:

- Safety guidance
- Crisis support information
- Professional referrals
- Educational disclaimer

Crisis routing bypasses:

- Emotion prediction
- CBT Agent generation
- ACT Agent generation
- Gemini generation through those agents
- Routine wellness recommendations
- Predicted-emotion check-in storage

The combined Crisis response is designed to use safety as its support type, leave emotion and progress null, and leave routine goals and resources empty.

### Emergency Support

For immediate danger in the United States, call 911.

For crisis support in the United States, call or text 988.

MindSpace is not an emergency response service.

The keyword-based safety system requires further testing and is not clinically validated.

---

## Check-In Storage Behavior

The database supports manually recorded emotional check-ins and model-predicted emotional categories.

The current implementation stores these categories in the mood field.

A model-predicted emotion should not be interpreted as a user-confirmed mood.

Repeated occurrences of the same mood for the same user and session reuse an existing check-in record.

Therefore, the check-in count does not necessarily represent the total number of conversation messages.

Concurrent duplicate-write protection requires further review.

---

## Goals and Progress

Goals are created and completed through explicit goal operations.

The coordinator does not automatically create goals from conversation messages.

Progress statistics include:

- Total goals
- Active goals
- Completed goals
- Goal completion percentage
- Emotional check-in count
- Completed exercise count

Goal completion percentage is calculated as:

```text
Completed Goals / Total Goals × 100
```

When no goals exist, the completion percentage is zero.

Displaying an educational exercise does not automatically mark it completed.

Exercise completion is recorded through a separate endpoint.

These statistics describe recorded activities and do not measure mental health improvement.

---

## Error Handling

MindSpace includes frontend and backend input validation.

| HTTP Status | Meaning |
|---|---|
| 200 | Successful request |
| 400 | Invalid coordinator input |
| 404 | Requested record or session not found |
| 422 | Request validation failed |
| 500 | Unexpected internal server error |
| 503 | Required system component unavailable |

The backend handles conditions including:

- Invalid user identifiers
- Invalid session identifiers
- Empty messages
- Unsupported support types
- Missing or mismatched sessions
- Missing machine learning models
- Reported agent failures
- Reported database failures

The frontend is designed to display understandable error messages when requests fail.

Some unexpected database exceptions and concurrent operations require additional testing.

---

## Testing
### Final Automated Test Results

| Test Category | Passed | Failed |
|---|---:|---:|
| Emotional Check-ins | 3 | 0 |
| Exercise Tracking | 4 | 0 |
| System Integration | 12 | 0 |
| CBT Agent | 3 | 0 |
| ACT Agent | 3 | 0 |
| Total | 25 | 0 |

- Pass rate: 100%
- Execution time: 12.41 seconds
- Python version: 3.14.0
- Testing framework: Pytest
- Testing date: December 2, 2026

All 25 collected automated tests passed successfully.
Additional end-to-end safety and manual testing
remain necessary.
The project uses automated and manual testing to evaluate individual components and integrated functionality.

### Run the Existing Wellness Tests

```powershell
python -m pytest tests -v
```

### Run the CBT and ACT Tests

```powershell
python -m pytest COSC490_Project5/test_agents.py -v
```

### Run the Integration Tests

```powershell
python -m pytest tests/test_final_integration.py -v
```

### Run the Combined Test Suite

```powershell
python -m pytest tests COSC490_Project5/test_agents.py -v
```

### Previously Verified Results

Earlier development testing recorded:

| Test Category | Passing Tests |
|---|---:|
| Emotional check-ins | 3 |
| Completed exercises | 4 |
| CBT Agent | 3 |
| ACT Agent | 3 |
| Total | 13 |

The final integration test file adds 12 planned automated checks covering frontend availability, API validation, resource responses, and endpoint registration.

The combined test target is 25 passing tests, subject to final execution and verification.

### Previously Documented Integration Checks

The team's earlier integration documentation recorded:

- Blank input rejection
- Numeric input rejection
- Emotion prediction
- Simulated emotion prediction failure
- Low, Elevated, and Crisis routing
- CBT educational responses
- ACT educational responses
- Mock-based Crisis bypass verification
- SQLite check-in storage
- Duplicate check-in handling
- Goal retrieval
- Goal completion
- Progress calculation
- Integrated FastAPI responses
- Invalid session rejection

A direct Gemini API connection was also successfully demonstrated during development.

### Final Verification Checklist

- [ ] Combined automated test suite passes
- [ ] MindSpace dashboard loads
- [ ] Frontend navigation works
- [ ] Live CBT Gemini generation works
- [ ] Live ACT Gemini generation works
- [ ] Gemini fallback behavior works
- [ ] Crisis requests bypass ordinary AI generation
- [ ] Crisis requests do not save predicted-emotion check-ins
- [ ] Crisis referral information appears
- [ ] Emotion classification results are reviewed
- [ ] Goal creation and completion work
- [ ] Database records persist after restart
- [ ] Emotional check-in history works
- [ ] Exercise completion tracking works
- [ ] Resource recommendations work
- [ ] Invalid requests are rejected
- [ ] Server disconnection is handled gracefully
- [ ] Automatic demonstration setup works
- [ ] Installation succeeds in a fresh environment
- [ ] Final GitHub pull request is reviewed

These checks must be confirmed before being reported as completed.

---

## Running the Terminal Demonstration

The coordinator can also be demonstrated directly through Python.

```powershell
python coordinator_agent.py
```

The terminal demonstration uses fictional identifiers and leaves wellness database integration disabled.

It demonstrates coordinator routing, safety screening, emotion prediction, and educational support.

---

## Security and Privacy

MindSpace is a controlled academic prototype.

Current safeguards include:

- API credentials stored outside source code
- Local environment configuration
- SQLite database excluded from version control
- Request validation
- Session ownership validation
- Educational disclaimers
- Safety and referral workflows
- Fictional demonstration data

The following features are required before any real-world deployment:

- Secure authentication
- User-level authorization
- Explicit consent for data storage and AI processing
- Privacy controls
- Data retention and deletion policies
- Secure database access
- Expanded safety evaluation
- Professional review
- Appropriate deployment security

Session ownership validation alone does not authenticate a caller.

The demonstration setup endpoint creates or retrieves a shared local account and is not suitable for public deployment.

---

## Current Limitations

- The application is not clinically validated.
- Emotion classification may produce incorrect predictions.
- Keyword-based safety screening may misclassify messages.
- AI-generated responses may contain inaccuracies.
- Referral suitability and geographic coverage require review.
- Production authentication is not implemented.
- Production authorization is not implemented.
- User consent controls require further development.
- Manually reported and predicted emotions share a database field.
- Concurrent duplicate check-in protection requires review.
- Check-in storage and response generation are not one atomic transaction.
- Final dependency compatibility requires verification in a fresh environment.
- Final system testing and team review are required before submission.

---

## Future Improvements

- Secure user registration and authentication
- Individual account management
- Improved emotion classification accuracy
- Separate storage for self-reported and predicted emotions
- Expanded automated safety testing
- Improved crisis detection
- Additional educational resources
- Personalized wellness preferences
- Interactive progress charts
- Voice input
- Text-to-speech functionality
- Mobile accessibility improvements
- Secure cloud deployment
- Docker containerization
- Continuous integration and automated testing
- Improved privacy and consent controls

---

## Final Demonstration Plan

The group presentation should demonstrate:

1. Application startup
2. MindSpace dashboard
3. Automatic demonstration user setup
4. Coordinator Agent routing
5. Emotion classification
6. CBT educational support
7. ACT educational support
8. Gemini response generation
9. Safety and referral workflows
10. Goal creation
11. Goal completion
12. Wellness resource recommendations
13. Emotional check-in storage
14. Exercise completion tracking
15. Progress statistics
16. Database persistence
17. API documentation
18. Automated testing results

All demonstration scenarios should use fictional information.

Screenshots should exclude API keys, private information, and sensitive records.

---

## Repository

GitHub:

https://github.com/Nayascodehous3/AI-Counseling-Capstone

Integrated development branch:

```text
feature/final-system-testing
```

---

## Academic Information

University: Morgan State University

Department: Computer Science

Course: COSC 490 — Senior Capstone

Project Title: Multi-Agent AI Psychological Counseling Support System

Application Name: MindSpace

Project Type: Undergraduate Senior Capstone

Development Team: Four Computer Science students

---

## Disclaimer

MindSpace is an educational software engineering project.

It is not a licensed counseling service, medical device, diagnostic tool, emergency response system, or replacement for professional mental health care.

The application is intended for controlled academic demonstrations using fictional information only.

---

Developed collaboratively as part of the Morgan State University Computer Science Senior Capstone.
