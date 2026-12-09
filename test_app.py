
from app import app

def test_home():
    tester = app.test_client()
    response = tester.get("/")

    assert response.status_code == 200
    assert response.content_type.startswith("text/html")
    assert "¡Hola Mundo!".encode("utf-8") in response.data
    assert b"DevOps CI/CD" in response.data

def test_health():
    tester = app.test_client()
    response = tester.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
