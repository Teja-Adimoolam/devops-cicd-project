
import pytest
from app.main import app, employees


@pytest.fixture
def client():
    employees.clear()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    employees.clear()


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "success"


def test_get_employees(client):
    response = client.get("/employees")
    assert response.status_code == 200
    assert response.json == []


def test_add_employee(client):
    response = client.post(
        "/employees",
        json={"name": "Teja", "role": "DevOps Engineer"}
    )
    assert response.status_code == 201
    assert response.json["name"] == "Teja"


def test_invalid_employee(client):
    response = client.post(
        "/employees",
        json={"name": "Teja"}
    )
    assert response.status_code == 400
