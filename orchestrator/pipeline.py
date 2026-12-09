print("pipeline.py is executing ...")

import asyncio
from langsmith import traceable
from langgraph.graph.state import CompiledStateGraph

from orchestrator.config import AGENT_TIMEOUT, PIPELINE_TIMEOUT, GITHUB_ORG, WORKSPACE_DIR, logger
from orchestrator.run_claude import run_claude
from orchestrator.pipeline_prompt import pipeline_prompt

# resolves to /workspaces/mvf-tiny/workspaces/test"
workspace = WORKSPACE_DIR / "test"
workspace.mkdir(parents=True, exist_ok=True)
graph = None

@traceable(run_type="chain")
async def create_app_infra(ticket_id: str, title: str) -> tuple[str, str]:
    prompt = pipeline_prompt(
        github_org=GITHUB_ORG,
        repo_name="test",
        repo_full="repo_full",
        title="title-test",
        ticket_id="1",
    )

    # bash is a claude built in tool
    # now json schemas are omitted for all other tools
    await run_claude(
        prompt=prompt,
        cwd=workspace,
        tools=["Bash"],
        allowed_tools=["Bash", "mcp__github__*"],
        permission_mode="bypassPermissions",
    )
    # removed "mcp__vercel__*", "mcp__supabase__*"
    return "hold", "hold"

@traceable(run_type="chain")
async def run_pipeline(ticket_id: str, title: str, state_name: str) -> None:

    # create the infrastructure
    repo_full, workspace_path = await create_app_infra(ticket_id, title)

    # invoke the graph
    config = {"configurable": {"thread_id": ticket_id}}
    initial: FactoryState = {
        "ticket_id": ticket_id,
        "title": title,
        "current_state": state_name,
        "error": "",
        "parent_issue_id": "",
        "subtasks": [],
        "stage_sub_issues": "fill-later_stage_subs",
        "repo_name": repo_full,
        "workspace_path": workspace_path,
    }
    await asyncio.wait_for(graph.ainvoke(initial, config), timeout=PIPELINE_TIMEOUT)    
