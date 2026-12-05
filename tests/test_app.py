from app.app import app


def test_home():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "My pipeline from"


def test_health():
    res = app.test_client().get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
