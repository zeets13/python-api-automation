import os
import requests
import pytest
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")


@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()

    # Sign in
    response = session.post(
        f"{BASE_URL}{LOGIN_PATH}",
        json={
            "email": EMAIL,
            "password": PASSWORD
        }
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data.get("token"), "Authentication token is missing"
    assert data.get("email"), "User email is missing"

    return session


def test_get_project_list(api_session):
    response = api_session.get(
        f"{BASE_URL}/v1/projects/list",
        params={"include_drafts": True}
    )

    assert response.status_code == 200, response.text

    projects = response.json()

    assert isinstance(projects, list)

    print(f"Number of projects retrieved: {len(projects)}")



def test_get_project_details(api_session):
    response = api_session.get(
        f"{BASE_URL}/v1/projects/list"
    )

    assert response.status_code == 200

    projects = response.json()

    assert len(projects) > 0, "No projects available"

    project_id = projects[0]["id"]

    details_response = api_session.get(
        f"{BASE_URL}/v1/projects/{project_id}"
    )

    assert details_response.status_code == 200

    project = details_response.json()
    

    assert project["id"] == project_id
    assert project.get("name")

    print("Project retrieved:", project["name"])