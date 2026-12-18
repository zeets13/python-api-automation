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

def test_valid_login():
    response = requests.post(
        LOGIN_URL,
        json={
            "email": EMAIL,
            "password": PASSWORD
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data.get("token")
    assert data.get("email")
    assert data.get("id")
