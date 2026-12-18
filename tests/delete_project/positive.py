
import json
import os
import requests
import pytest

BASE_URL = os.getenv("BASE_URL")
PROJECT_DETAILS_URL = f"{BASE_URL}/v1/projects"


def test_delete_project_by_valid_id(api_session):
    project_id = "68a6ef16-9a08-4f31-a0c6-080d7245b7d0"

    response = api_session.delete(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    assert response.status_code == 204

def test_delete_project_by_invalid_id(api_session):

    project_id = "invalid-project-id"

    response = api_session.delete(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code in [404, 422]


def test_delete_nonexistent_project(api_session):

    project_id = "00000000"

    response = api_session.delete(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code == 404


def test_delete_project_without_authentication():

    project_id = " 68a6ef16-9a08-4f31-a0c6-080d7245b7d0"

    response = requests.delete(
        f"{PROJECT_DETAILS_URL}/{project_id}"
    )

    print("Response:", response.status_code)
    print(response.text)

    assert response.status_code in [401, 403]
