from collections.abc import Iterable
from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions
from claude_agent_sdk import query as claude_query

from helper.timestamp_file import timestamp_file


async def run_claude(prompt: str, cwd: Path) -> str:
    options = ClaudeAgentOptions(
        stderr=lambda line: print(f"[claude stderr] {line}"),
        cwd=str(cwd),
        
        # set minimum tool use to reduce tokens and prevent mistakes
        # default is None but setting explicitly; use "bypassPermissions" for open access
        permission_mode=None,
        tools=["Bash"],
        allowed_tools=["Bash", "mcp__github__*", "mcp__vercel__*"],
        mcp_servers = "/workspaces/mvf-tiny/.claude/.mcp.json"
    )

    output_parts: list[str] = []
    async for message in claude_query(prompt=prompt, options=options):
        if hasattr(message, "content") and isinstance(message.content, Iterable):
            for block in message.content:
                if hasattr(block, "text") and isinstance(block.text, str):
                    output_parts.append(block.text)
    result = "".join(output_parts)
    timestamp_file(result, "claude_output_")
    return result