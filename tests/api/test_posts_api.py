import pytest
import pytest, requests

BASE = "https://jsonplaceholder.typicode.com"

@pytest.mark.req("REQ-006")
def test_get_post_has_expected_fields():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200
    assert set(r.json()) == {"userId", "id", "title", "body"}

@pytest.mark.req("REQ-007")
def test_missing_post_returns_404():
    assert requests.get(f"{BASE}/posts/99999", timeout=10).status_code == 404

@pytest.mark.req("REQ-008")
def test_create_post_returns_201():
    r = requests.post(f"{BASE}/posts", json={"title": "qa", "body": "check", "userId": 1}, timeout=10)
    assert r.status_code == 201
    assert r.json()["title"] == "qa"
