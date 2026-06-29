from fastapi.testclient import TestClient

def test_read_root(client: TestClient):
    """
    Test the root welcome endpoint.
    """
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to the FastAPI LLM Backend" in response.json()["message"]

def test_read_health(client: TestClient):
    """
    Test the API V1 health check endpoint.
    """
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "Backend is running smoothly"}
