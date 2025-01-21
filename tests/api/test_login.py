import requests
from utils.config import API_URL, TIMEOUT


def test_login_success():
    r = requests.post(f"{API_URL}/login",
                      json={"user": "qa", "pass": "secret"}, timeout=TIMEOUT)
    assert r.status_code == 200
    assert "token" in r.json()


def test_login_bad_password():
    r = requests.post(f"{API_URL}/login",
                      json={"user": "qa", "pass": "wrong"}, timeout=TIMEOUT)
    assert r.status_code == 401
