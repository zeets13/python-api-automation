
import os
import requests
import pytest
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
LOGIN_PATH = os.getenv("LOGIN_PATH")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

LOGIN_URL = f"{BASE_URL}{LOGIN_PATH}"
@pytest.mark.parametrize(
    "payload, expected_codes",
    [
        (
            {"email": EMAIL, "password": "WrongPassword123"},
            [401, 403]
        ),
        (
            {"email": "invaliduser@example.com", "password": PASSWORD},
            [401, 403, 404]
        ),
        (
            {"email": "", "password": PASSWORD},
            [400, 401, 422]
        ),
        (
            {"email": EMAIL, "password": ""},
            [400, 401, 422]
        ),
        (
            {"email": "invalid-email", "password": PASSWORD},
            [400, 401, 422]
        ),
        (
            {"password": PASSWORD},
            [400, 422]
        ),
        (
            {"email": EMAIL},
            [400, 422]
        ),
        (
            {},
            [400, 422]
        )
    ]
)
def test_invalid_login(payload, expected_codes):

    response = requests.post(
        LOGIN_URL,
        json=payload
    )

    assert response.status_code in expected_codes, (
        f"Unexpected status: {response.status_code}, "
        f"Response: {response.text}"
    )