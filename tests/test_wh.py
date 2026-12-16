"""Test the webhook endpoint in memory via ASGITransport and LifespanManager ( no network or mock server needed )"""

# python packages
from pathlib import Path

# external packages
import pytest
from asgi_lifespan import LifespanManager
from httpx import ASGITransport, AsyncClient

# user packages
from orchestrator.start import app

# saved webhook
PAYLOAD = (Path(__file__).parent.parent / "logs" / "webhook.json").read_bytes()


@pytest.mark.asyncio
async def test_wh():
    # used for test purposes and to make sure lifespan runs
    async with (
        LifespanManager(app),
        AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client,
    ):
        res = await client.post("/webhook/linear", content=PAYLOAD)
    assert res.status_code == 200 and res.json() == {"ok": True}
