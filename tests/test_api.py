from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    response = client.post(
        "/register",
        json={
            "username": "testuser_pytest",
            "password": "123456"
        }
    )
    assert response.status_code in [200, 400]

def test_login():
    response = client.post(
        "/login",
        json={
            "username": "testuser_pytest",
            "password": "123456"
        }
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_create_record():
    # login first
    login = client.post(
        "/login",
        json={
            "username": "testuser_pytest",
            "password": "123456"
        }
    )

    token = login.json()["access_token"]

    # create record
    response = client.post(
        "/records",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "title": "Pytest Record",
            "description": "Testing API"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Pytest Record"
