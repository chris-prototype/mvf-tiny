import asyncio
import re
from collections.abc import Iterable

from langsmith import traceable
from langgraph.types import Command

from orchestrator.config import AGENT_TIMEOUT, PIPELINE_TIMEOUT, GITHUB_ORG, WORKSPACE_DIR, logger

graph=None
prompt="placeholder"
workspace = WORKSPACE_DIR / "placeholder"

# start.py calls run_pipeline which calls create_app_infra
@traceable(run_type="chain")
async def create_app_infra(ticket_id: str, title: str) -> tuple[str, str]:

    try:
        from claude_agent_sdk import query as claude_query, ClaudeAgentOptions
        options = ClaudeAgentOptions(
            cwd=str(workspace),
            permission_mode="bypassPermissions",
            allowed_tools=["Bash", "mcp__github__*", "mcp__vercel__*", "mcp__supabase__*"],
        )
        output_parts: list[str] = []
        async for message in claude_query(prompt=prompt, options=options):
            if hasattr(message, "content") and isinstance(message.content, Iterable):
                for block in message.content:
                    if hasattr(block, "text") and isinstance(block.text, str):
                        output_parts.append(block.text)
        return 'hold', 'hold'

    except ImportError:
        workspace.mkdir(parents=True, exist_ok=True)
        return 'hold', 'hold'


@traceable(run_type="chain")
async def run_pipeline(ticket_id: str, title: str, state_name: str) -> None:
    ticket_id='ticket_id'
    title='title'
    config = {"configurable": {"thread_id": ticket_id}}
    repo_full, workspace_path = await create_app_infra(ticket_id, title)

