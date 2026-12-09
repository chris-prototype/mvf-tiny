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


    
"""
The authenticated user is known as the viewer and has a unique id or UUID similar to the issues.

print(asyncio.run(_linear_gql("{ viewer { id name } }")))

{
    "data": {
        "viewer": {
            "id": "c7d502e0-4264-4c20-8ad7-d6ff237834dd",
            "name": "chris",
        }
    }
}
    
Linear has 4 built in issues.  First user issue is at position 5

print(asyncio.run(_linear_gql("{ issues { nodes { id identifier title } } }")))

{
    "data": {
        "issues": {
            "nodes": [
                {
                    "id": "d96ae94c-2f08-47ad-ace9-a8e5230bf181",
                    "identifier": "TES-5",
                    "title": 'Create minimal "Hello World" web application',
                },
                {
                    "id": "e0a99c4a-fe55-4029-b82c-70ca1a77659f",
                    "identifier": "TES-2",
                    "title": "Connect your tools",
                },
                {
                    "id": "a10cead5-b8d3-4079-8b80-d14302d3c65d",
                    "identifier": "TES-4",
                    "title": "Set up your teams",
                },
                {
                    "id": "7522555d-5e45-45f6-a3b4-65e6e9e02272",
                    "identifier": "TES-1",
                    "title": "Get familiar with Linear",
                },
                {
                    "id": "1528a669-7fd3-4a1d-bb14-8d09ba8ee8a4",
                    "identifier": "TES-3",
                    "title": "Import your data",
                },
            ]
        }
    }
}

"""