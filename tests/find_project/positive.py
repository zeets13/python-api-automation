
import json
import os
import requests
import pytest

BASE_URL = os.getenv("BASE_URL")
PROJECT_DETAILS_URL = f"{BASE_URL}/v1/projects"


def test_get_project_by_valid_id(api_session):
    project_id = "9dbeb1c8-3352-4cf5-9f00-8ca5f0acc4c1"

    response = api_session.get(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    assert response.status_code == 200

    data = response.json()
    print(json.dumps(data, indent=4))

    assert data["id"] == project_id
    assert "name" in data
    assert "project_type" in data

def test_get_project_by_invalid_id(api_session):

    project_id = "invalid-project-id"

    response = api_session.get(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code in [404, 422]


def test_get_nonexistent_project(api_session):

    project_id = "00000000-0000-0000-0000-000000000000"

    response = api_session.get(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code == 404


def test_get_project_without_authentication():

    project_id = "YOUR_EXISTING_PROJECT_ID"

    response = requests.get(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code in [401, 403]
