from collections.abc import Iterable
from datetime import datetime, timedelta
from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions, query as claude_query

async def run_claude(prompt: str, cwd: Path, allowed_tools: list[str], tools: list[str], permission_mode: str) -> str:
    options = ClaudeAgentOptions(
        stderr=lambda line: print(f"[claude stderr] {line}"),
        cwd=str(cwd),
        permission_mode=permission_mode,
        allowed_tools=allowed_tools,
        tools=tools,
        mcp_servers = "/workspaces/mvf-tiny/.claude/.mcp.json"
    )

    output_parts: list[str] = []
    async for message in claude_query(prompt=prompt, options=options):
        if hasattr(message, "content") and isinstance(message.content, Iterable):
            for block in message.content:
                if hasattr(block, "text") and isinstance(block.text, str):
                    output_parts.append(block.text)
    result = "".join(output_parts)
    
    ts = datetime.now() - timedelta(hours=6)
    Path("..", "logs").mkdir(exist_ok=True)
    Path("..", "logs", f"claude_output_{ts:%Y_%m_%d_%H_%M_%S}.md").write_text(result, encoding="utf-8")
    
    return result

'''
setting_sources is unset so this script will look for ~/.claude and .claude in the cwd passed in
note ~/.claude/settings.json can be overwritten by other clause setting.json files
'''
