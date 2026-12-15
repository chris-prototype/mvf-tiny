# test claude agent local

import asyncio

from claude_agent_sdk import ClaudeAgentOptions, SystemMessage
from claude_agent_sdk import query as claude_query


async def main() -> None:
    options = ClaudeAgentOptions(
        model="claude-haiku-5-5",
        tools=[],
        allowed_tools=[],
    )

    async for message in claude_query(prompt="hi", options=options):
        if isinstance(message, SystemMessage) and message.subtype == "init":

            # local meta data, does not come from the server
            print("Init metadata:", message.data)
            
            # break out of request before we send a request to the server
            break

# should burn 0 tokens, but we need to verify a request is not sent
asyncio.run(main())