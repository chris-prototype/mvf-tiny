import asyncio
from claude_agent_sdk import ClaudeAgentOptions, SystemMessage, query as claude_query


async def main() -> None:
    options = ClaudeAgentOptions(
        model="claude-haiku-5-5",
        tools=[],
        allowed_tools=[],
    )

    async for message in claude_query(prompt="hi", options=options):
        if isinstance(message, SystemMessage) and message.subtype == "init":
            print("Init metadata:", message.data)
            break


asyncio.run(main())