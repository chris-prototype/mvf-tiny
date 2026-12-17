print("start.py is executing ...")

# python packages
import json
from contextlib import asynccontextmanager

# external packages
import uvicorn
from fastapi import BackgroundTasks, FastAPI, Request
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langsmith import traceable

# user packages
from orchestrator import pipeline
from orchestrator.graph import build_graph
from orchestrator.linear_wh_dataclass import extract_linear_webhook_fields


# returns a context manager, otherwise it would return a raw generator object ( b.c. of yield )
@asynccontextmanager
async def lifespan(app: FastAPI):

    # startup happens before yield and finish happens after yield
    # move the database and graph build outside of lifespan later possibly to enhance testing
    async with AsyncSqliteSaver.from_conn_string(
        "../database/factory.db"
    ) as db_checkpointer:
        builder = build_graph()

        # langgraph will save the graph state at every step in the database
        graph = builder.compile(checkpointer=db_checkpointer)
        pipeline.graph = graph

        # give access to routes and tests
        app.state.db_checkpointer = db_checkpointer
        app.state.graph = graph

        yield None


# lifespan represents 1 type of 3 events defined by ASGI - http, websocket, lifespan
app = FastAPI(title="Software Factory", lifespan=lifespan)


# health check
@app.get("/health")
async def health():
    return {"status": "ok"}


@traceable(run_type="chain")
@app.post("/webhook/linear")
async def webhook_linear(request: Request, background_tasks: BackgroundTasks):
    body = await request.body()
    payload = json.loads(body)
    fields = extract_linear_webhook_fields(payload)
    # print(fields)

    # this will run run_pipeline in the background
    # ty requires
    if fields.ticket_id and fields.title and fields.state_type:
        background_tasks.add_task(
            pipeline.run_pipeline, fields.ticket_id, fields.title, fields.state_type
        )
    return {"ok": True}


if __name__ == "__main__":
    uvicorn.run("start:app", reload=True)
