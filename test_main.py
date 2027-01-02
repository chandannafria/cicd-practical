
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Employee API Running"
    }


def test_employees():
    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_single_employee():
    response = client.get("/employees/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Chandan"
    }
    
def test_employee_not_found():
    response = client.get("/employees/100")

    assert response.status_code == 200
    assert response.json() == {
        "error": "Employee not found"
    }
    
def test_demo_failure():
    assert 10 + 20 == 30


