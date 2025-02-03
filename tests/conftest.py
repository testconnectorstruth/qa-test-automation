import pytest
import requests
from utils.config import API_URL, TIMEOUT


@pytest.fixture
def auth_token():
    r = requests.post(f"{API_URL}/login",
                      json={"user": "qa", "pass": "secret"}, timeout=TIMEOUT)
    return r.json()["token"]
