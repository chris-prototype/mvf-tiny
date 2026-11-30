from langsmith import traceable
from typing import Any

import httpx

LINEAR_GQL = "https://api.linear.app/graphql"
LINEAR_TIMEOUT = 30 # seconds

@traceable(run_type="tool")
async def _linear_gql(query: str) -> dict[str, Any] | None:
    try:
        async with httpx.AsyncClient(timeout=LINEAR_TIMEOUT) as client:
            resp = await client.post(
                LINEAR_GQL,
                json={"query": "foo"},
                headers={"Authorization": "LINEAR_API_KEY_HOLDER"},
            )

    # catches errors including timeout
    except Exception as e:
        return {"error": e}

    if resp.status_code != 200:
        return {"error": resp.status_code}
        