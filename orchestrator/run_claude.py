from collections.abc import Iterable
from pathlib import Path
from claude_agent_sdk import ClaudeAgentOptions, query as claude_query


async def run_claude(prompt: str, cwd: Path, allowed_tools: list[str], tools: list[str], permission_mode: str) -> str:
    options = ClaudeAgentOptions(
        cwd=str(cwd),
        permission_mode=permission_mode,
        allowed_tools=allowed_tools,
        tools=tools,
    )

    output_parts: list[str] = []
    async for message in claude_query(prompt=prompt, options=options):
        if hasattr(message, "content") and isinstance(message.content, Iterable):
            for block in message.content:
                if hasattr(block, "text") and isinstance(block.text, str):
                    output_parts.append(block.text)
    result = "".join(output_parts)
    print(f"DEBUG claude_output: path={Path('claude_output.md').resolve()} cwd={Path.cwd()} len={len(result)}")

    # DEBUG claude_output: path=/workspaces/mvf-tiny/tests/claude_output.md cwd=/workspaces/mvf-tiny/tests len=1443
    Path("claude_output.md").write_text(result, encoding="utf-8")
    return result