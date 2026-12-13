from pathlib import Path
import pytest
from httpx import AsyncClient, ASGITransport
from asgi_lifespan import LifespanManager

from start import app  # adjust module name if not `start.py`

# inject a saved payload to test static content
PAYLOAD = (Path(__file__).parent / "logs" / "webhook.json").read_bytes()

@pytest.mark.asyncio
async def test_webhook_linear():
    # used for test purposes and to make sure lifespan passed to app runs
    async with LifespanManager(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:

            # post the payload, the app route handler will pick it up
            res = await client.post("/webhook/linear", content=PAYLOAD)

    assert res.status_code == 200 and res.json() == {"ok": True}
