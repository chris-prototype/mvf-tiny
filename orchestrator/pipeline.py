from langsmith import traceable

from orchestrator.config import AGENT_TIMEOUT, PIPELINE_TIMEOUT, GITHUB_ORG, WORKSPACE_DIR, logger

from orchestrator.run_claude import run_claude
prompt="placeholder"
workspace = WORKSPACE_DIR / "placeholder"

# start.py calls run_pipeline which calls create_app_infra
@traceable(run_type="chain")
async def create_app_infra(ticket_id: str, title: str) -> tuple[str, str]:
    await run_claude(
        prompt=prompt,
        cwd=workspace,
        allowed_tools=["Bash", "mcp__github__*", "mcp__vercel__*", "mcp__supabase__*"],
        permission_mode="bypassPermissions",
    )
    return "hold", "hold"


@traceable(run_type="chain")
async def run_pipeline(ticket_id: str, title: str, state_name: str) -> None:
    ticket_id='ticket_id'
    title='title'
    config = {"configurable": {"thread_id": ticket_id}}
    repo_full, workspace_path = await create_app_infra(ticket_id, title)

