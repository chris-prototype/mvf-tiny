import asyncio
import os

from openrouter_agent import OpenRouter, call_model


async def run_openrouter() -> None:
    client = OpenRouter(api_key=os.environ["OPENROUTER_API_KEY"])
    result = call_model(
        client,
        {
            "model": "openrouter/free",
            "input": "Hello world!",
        },
    )
    print(await result.get_text())


if __name__ == "__main__":
    asyncio.run(run_openrouter())
