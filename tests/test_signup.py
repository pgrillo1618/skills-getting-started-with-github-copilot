from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module


INITIAL_ACTIVITIES = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"],
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"],
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"],
    },
}


@pytest.fixture(autouse=True)
def reset_activities():
    app_module.activities = deepcopy(INITIAL_ACTIVITIES)
    yield
    app_module.activities = deepcopy(INITIAL_ACTIVITIES)


def test_duplicate_signup_is_rejected():
    client = TestClient(app_module.app)

    first_response = client.post(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )
    assert first_response.status_code == 200

    second_response = client.post(
        "/activities/Chess Club/signup?email=student@mergington.edu"
    )

    assert second_response.status_code == 409
    assert "already signed up" in second_response.json()["detail"].lower()

    activity = app_module.activities["Chess Club"]
    assert activity["participants"].count("student@mergington.edu") == 1
