print("start.py is executing ...")

# python packages
import json
from contextlib import asynccontextmanager

import uvicorn
from fastapi import BackgroundTasks, FastAPI, Request
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

# external packages
from langsmith import traceable

from orchestrator import pipeline

# user packages
from orchestrator.graph import build_graph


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
    print(payload)
    background_tasks.add_task(pipeline.run_pipeline, "ticket_id", "title", "state_name")
    return {"ok": True}


if __name__ == "__main__":
    uvicorn.run("start:app", reload=True)
