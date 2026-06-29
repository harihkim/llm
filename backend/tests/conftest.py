import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

@pytest.fixture(scope="module")
def client() -> TestClient:
    """
    Fixture providing a test client initialized with the FastAPI app.
    """
    with TestClient(app) as c:
        yield c
