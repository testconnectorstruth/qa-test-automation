import requests
from utils.config import API_URL, TIMEOUT


def test_list_users_requires_auth():
    r = requests.get(f"{API_URL}/users", timeout=TIMEOUT)
    assert r.status_code == 401


def test_create_and_fetch_user(auth_token):
    h = {"Authorization": f"Bearer {auth_token}"}
    created = requests.post(f"{API_URL}/users", headers=h,
                            json={"name": "Jane"}, timeout=TIMEOUT)
    assert created.status_code == 201
    uid = created.json()["id"]
    got = requests.get(f"{API_URL}/users/{uid}", headers=h, timeout=TIMEOUT)
    assert got.json()["name"] == "Jane"
