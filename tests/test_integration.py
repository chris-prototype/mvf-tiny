# external package
from fastapi.testclient import TestClient

# user package
from orchestrator.start import app


# TestClient(app) mimics a server, but produces a client context manager
def test_integration():
    with TestClient(app) as client:
        assert client.post("/webhook/linear", json={}).json() == {"ok": True}


# does not call lifespan
# simply instantiating app will not run lifespan; it must be used with an ASGI server or a 'with' block
# def test_start():
#     assert TestClient(app).post("/webhook/linear", json={}).json() == {"ok": True}
