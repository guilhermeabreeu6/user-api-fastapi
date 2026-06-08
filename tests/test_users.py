from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_user():

    payload = {
        "name": "Guilherme",
        "email": "gui@email.com"
    }

    response = client.post(
        "/users",
        json=payload
    )

    assert response.status_code == 200

    body = response.json()

    assert body["name"] == payload["name"]
    assert body["email"] == payload["email"]