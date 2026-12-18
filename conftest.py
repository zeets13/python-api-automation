import os
import requests
import pytest
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

LOGIN_PATH = os.getenv("LOGIN_PATH")


@pytest.fixture(scope="session")
def api_session():

    session = requests.Session()

    response = session.post(
        f"{BASE_URL}{LOGIN_PATH}",
        json={
            "email": EMAIL,
            "password": PASSWORD
        }
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data.get("token")

    session.headers.update({
        "Authorization": f"{data['token']}"
    })

    return session


@pytest.fixture
def valid_token(api_session):
    return api_session.headers["Authorization"]
    