
import pytest
import requests
from tests.project_create.create import PROJECT_CREATE_URL, create_project_payload

@pytest.mark.parametrize(
    "field,value",
    [
        ("name", None),
        ("scale", "invalid_scale"),
        ("setup", "invalid_setup")
    ]
)
def test_create_project_invalid_data(api_session, field, value):

    payload = create_project_payload()
    payload[field] = value

    response = api_session.post(
        PROJECT_CREATE_URL,
        json=payload
    )

    assert response.status_code in [400, 422], (
        f"Field: {field}, "
        f"Status: {response.status_code}, "
        f"Response: {response.text}"
    )

def test_create_project_missing_name(api_session):

    payload = create_project_payload()
    del payload["name"]

    response = api_session.post(
        PROJECT_CREATE_URL,
        json=payload
    )
    assert response.status_code in [400, 422], response.text

def test_create_project_empty_body(api_session):

    response = api_session.post(
        PROJECT_CREATE_URL,
        json={}
    )
    assert response.status_code in [400, 422], response.text

def test_create_project_without_authentication():

    payload = create_project_payload()

    response = requests.post(
        PROJECT_CREATE_URL,
        json=payload
    )

    assert response.status_code in [401, 403], response.text

def test_create_project_invalid_token():

    payload = create_project_payload()

    response = requests.post(
        PROJECT_CREATE_URL,
        json=payload,
        headers={
            "Authorization": "Bearer invalid_token_123"
        }
    )
    assert response.status_code in [401, 403], response.text