from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_invalid_email():

    payload = {
        "name": "Guilherme",
        "email": "email_invalido"
    }

    response = client.post(
        "/users",
        json=payload
    )

    assert response.status_code == 422