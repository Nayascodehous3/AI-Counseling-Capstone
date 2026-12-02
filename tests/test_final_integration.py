
from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_backend_connection():
    response = client.get("/")
    assert response.status_code == 200


def test_frontend_available():
    response = client.get("/mindspace")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_frontend_css_available():
    response = client.get("/static/style.css")
    assert response.status_code == 200


def test_frontend_javascript_available():
    response = client.get("/static/script.js")
    assert response.status_code == 200


def test_chat_invalid_user():
    response = client.post(
        "/api/chat",
        json={
            "user_id": -1,
            "session_id": 11,
            "message": "I am stressed about exams.",
            "support_type": "CBT",
            "concern": "stress"
        }
    )

    assert response.status_code == 422


def test_chat_empty_message():
    response = client.post(
        "/api/chat",
        json={
            "user_id": 25,
            "session_id": 11,
            "message": "",
            "support_type": "CBT",
            "concern": "stress"
        }
    )

    assert response.status_code == 422


def test_chat_invalid_support_type():
    response = client.post(
        "/api/chat",
        json={
            "user_id": 25,
            "session_id": 11,
            "message": "I am stressed.",
            "support_type": "INVALID",
            "concern": "stress"
        }
    )

    assert response.status_code == 422


def test_chat_invalid_session_id():
    response = client.post(
        "/api/chat",
        json={
            "user_id": 25,
            "session_id": -1,
            "message": "I am stressed.",
            "support_type": "CBT"
        }
    )

    assert response.status_code == 422


def test_stress_resource():
    response = client.get(
        "/api/member4/resources/stress"
    )

    assert response.status_code == 200

    data = response.json()

    assert "title" in data
    assert "description" in data
    assert "disclaimer" in data


def test_anxiety_resource():
    response = client.get(
        "/api/member4/resources/anxiety"
    )

    assert response.status_code == 200

    data = response.json()

    assert "title" in data
    assert "description" in data


def test_unknown_resource():
    response = client.get(
        "/api/member4/resources/unknown"
    )

    assert response.status_code == 200

    data = response.json()

    assert "title" in data
    assert "description" in data


def test_api_documentation():
    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    assert "/api/chat" in paths
    assert "/api/member4/goals" in paths
    assert "/api/member4/progress/{user_id}" in paths
    assert "/api/member4/checkins" in paths
    assert "/api/member4/exercises" in paths
