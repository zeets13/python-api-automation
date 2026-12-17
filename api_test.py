import os
import pytest
import requests
import json
from dotenv import load_dotenv

load_dotenv()

base_url = "https://gorest.co.in/public/v3"
token = os.getenv("ACCESS_TOKEN")

header = {"Authorization": f"Bearer {token}"}

@pytest.fixture
def create_user():
    url = base_url + "/users"
    body = {
        "email": "user12@example.ai.com",
        "name": "New User",
        "status": "active"
    }

    response = requests.post(url, headers=header, json=body)
    assert response.status_code == 201

    user_id = response.json()["id"]
    yield user_id

    requests.delete(
        base_url + "/users/" + str(user_id),
        headers=header
    )

def test_get_request():
    url = base_url + "/users"
    response = requests.get(url, headers=header)

    assert response.status_code == 200

    assert response.headers["Content-Type"] == "application/json"
    assert response.elapsed.total_seconds() < 2

    body = response.json()
    assert isinstance(body, dict)
    assert "data" in body
    assert "meta" in body

    users = body["data"]
    assert len(users) > 0

    required_fields = ["id", "name", "email","status"]

    assert isinstance(users, list)
    for user in users:
        for field in required_fields:
            assert field in user

        assert user['id'] is not None
        assert user['name'] is not None
        assert '@' in user['email']
        assert user['status'] in ['active', 'inactive']

    print(json.dumps(body, indent=4))

def test_get_user_request(create_user):
    url = base_url + "/users/" + str(create_user)

    response = requests.get(url, headers=header)

    assert response.status_code == 200

    assert response.headers["Content-Type"].startswith("application/json")

    assert response.elapsed.total_seconds() < 2

    body = response.json()
    assert isinstance(body, dict)

    assert body["id"] == create_user

    required_fields = ["id", "name", "email", "status"]

    for field in required_fields:
        assert field in body
        assert body[field] is not None

    assert body["name"].strip() != ""
    assert "@" in body["email"]
    assert body["status"] in ["active", "inactive"]

    print(json.dumps(body, indent=4))


def test_patch_request(create_user):
    url = base_url + "/users/" + str(create_user)
    before_update = requests.get(url, headers=header)
    assert before_update.status_code == 200

    before = before_update.json()
    update_body = {
        "name": "ABCD"
    }
    response = requests.patch(url, headers=header,json=update_body)

    assert response.status_code == 200

    assert response.headers["Content-Type"].startswith("application/json")

    assert response.elapsed.total_seconds() < 2

    body = response.json()

    assert isinstance(body, dict)

    assert body["name"] == "ABCD"

    assert body["id"] == create_user

    assert body["email"] == before["email"]
    assert body["status"] == before["status"]

    get_response = requests.get(url, headers=header)

    assert get_response.status_code == 200
    assert get_response.json()["name"] == "ABCD"

    print(json.dumps(body, indent=4))
