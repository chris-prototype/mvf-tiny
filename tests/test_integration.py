from fastapi.testclient import TestClient

from orchestrator.start import app


# simply instantiating app will not run lifespan; it must be used with an ASGI server or a with block
# TestClient(app) mimics a server, but produces a client
# client.post() sends all requests to this local server in a closed loop mimicing a linear webhook
def test_integration():
    with TestClient(app) as client:
        assert client.post("/webhook/linear", json={}).json() == {"ok": True}


# does not call lifespan
# def test_start():
#     assert TestClient(app).post("/webhook/linear", json={}).json() == {"ok": True}
