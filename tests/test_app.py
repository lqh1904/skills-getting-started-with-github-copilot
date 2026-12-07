import pathlib
import sys
from fastapi.testclient import TestClient

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from app import app  # noqa: E402

client = TestClient(app)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data


def test_signup_and_duplicate_rejected():
    activity = "Chess Club"
    email = "pytest-student@mergington.edu"
    resp = client.post(f"/activities/{activity}/signup", params={"email": email})
    assert resp.status_code == 200
    dup = client.post(f"/activities/{activity}/signup", params={"email": email})
    assert dup.status_code == 400


def test_signup_unknown_activity_returns_404():
    resp = client.post("/activities/Unknown%20Club/signup", params={"email": "a@mergington.edu"})
    assert resp.status_code == 404
