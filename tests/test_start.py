from fastapi.testclient import TestClient
from orchestrator.start import app

def test_start():
    assert TestClient(app).post("/webhook/linear", json={}).json() == {"ok": True}