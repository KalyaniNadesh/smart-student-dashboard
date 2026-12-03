import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_health(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_stats(client):
    body = client.get("/api/stats").get_json()
    for key in ["total_students", "total_faculty", "departments", "courses", "attendance_percentage"]:
        assert key in body
    assert body["total_students"] > 0
    assert 0 <= body["attendance_percentage"] <= 100


def test_attendance(client):
    body = client.get("/api/attendance").get_json()
    assert len(body["departments"]) > 0
    assert len(body["weekly_trend"]) == 5
    assert body["present_today"] + body["absent_today"] == body["total_students"]


def test_announcements(client):
    body = client.get("/api/announcements").get_json()
    assert isinstance(body, list) and len(body) > 0
    assert {"title", "message", "priority", "date"} <= set(body[0])


def test_events_are_upcoming_and_sorted(client):
    body = client.get("/api/events").get_json()
    assert len(body) > 0
    assert all(e["days_left"] >= 0 for e in body)
    dates = [e["date"] for e in body]
    assert dates == sorted(dates)


def test_unknown_route_returns_json_404(client):
    res = client.get("/api/does-not-exist")
    assert res.status_code == 404
    assert res.get_json()["error"] == "Not found"
