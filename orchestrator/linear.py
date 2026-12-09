import asyncio
import os
from typing import Any

import httpx
from langsmith import traceable

LINEAR_GQL = "https://api.linear.app/graphql"
LINEAR_TIMEOUT = 30  # seconds


@traceable(run_type="tool")
async def _linear_gql(query: str) -> dict[str, Any] | None:
    try:
        async with httpx.AsyncClient(timeout=LINEAR_TIMEOUT) as client:
            resp = await client.post(
                LINEAR_GQL,
                json={"query": query},
                headers={"Authorization": os.environ["LINEAR_API_KEY"]},
            )

    # catches errors including timeout
    except Exception as e:
        return {"error": e}

    if resp.status_code != 200:
        return {"error": resp.status_code}

    return resp.json()


if __name__ == "__main__":
    print(asyncio.run(_linear_gql("{ viewer { id name } }")))