print("pipeline.py is executing ...")


import asyncio


from langsmith import traceable


from agents.run_claude import run_claude
from orchestrator.config import (
    GITHUB_ORG,
    PIPELINE_TIMEOUT,
    WORKSPACE_DIR,
)
from orchestrator.graph import FactoryState
from orchestrator.pipeline_helper import slugify
from orchestrator.pipeline_prompt import pipeline_prompt

# types
from langgraph.graph.state import CompiledStateGraph
from langchain_core.runnables import RunnableConfig

graph: CompiledStateGraph

# add / some_dir later to refine
workspace = WORKSPACE_DIR
workspace.mkdir(parents=True, exist_ok=True)

@traceable(run_type="chain")
async def create_app_infra(ticket_id: str, title: str) -> tuple[str, str]:
    repo_name = slugify(title)
    prompt = pipeline_prompt(
        github_org=GITHUB_ORG,
        repo_name=repo_name,
        repo_full=f"{GITHUB_ORG}/{repo_name}",
        title=title,
        ticket_id=ticket_id,
    )

    await run_claude(
        prompt=prompt,
        cwd=workspace,
    )
    return "hold", "hold"


@traceable(run_type="chain")
async def run_pipeline(ticket_id: str, title: str, state_type: str) -> None:

    # print(locals())

    # create the infrastructure using an agent
    repo_full, workspace_path = await create_app_infra(ticket_id, title) # ty: ignore[invalid-argument-type]
    print(repo_full, workspace_path)

    # invoke the graph using ticket_id, title, state_type
    config: RunnableConfig = {"configurable": {"thread_id": ticket_id}}
    initial: FactoryState = {
        "ticket_id": ticket_id,
        "title": title,
        "current_state": state_type,
    }
    await asyncio.wait_for(graph.ainvoke(initial, config), timeout=PIPELINE_TIMEOUT)
