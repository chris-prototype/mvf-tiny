from langsmith import traceable
from orchestrator.config import AGENT_TIMEOUT, PIPELINE_TIMEOUT, GITHUB_ORG, WORKSPACE_DIR, logger
from orchestrator.run_claude import run_claude

workspace = WORKSPACE_DIR / "placeholder"

@traceable(run_type="chain")
async def create_app_infra(ticket_id: str, title: str) -> tuple[str, str]:
    prompt="placeholder"
    await run_claude(
        prompt=prompt,
        cwd=workspace,
        allowed_tools=["Bash", "mcp__github__*", "mcp__vercel__*", "mcp__supabase__*"],
        permission_mode="bypassPermissions",
    )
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
        "stage_sub_issues": stage_subs,
        "repo_name": repo_full,
        "workspace_path": workspace_path,
    }
    await asyncio.wait_for(graph.ainvoke(initial, config), timeout=PIPELINE_TIMEOUT)    

