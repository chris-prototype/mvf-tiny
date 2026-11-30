# python packages
from contextlib import asynccontextmanager

# external packages
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from fastapi import FastAPI

# user packages
from orchestrator.graph import build_graph


# returns a context manager instead of running the body
# otherwise it would return a raw generator object ( any function using yield does this )
@asynccontextmanager
async def lifespan(app: FastAPI):

    # startup happens before yield and finish happens after yield
    # checkpointer holds the db connection
    async with AsyncSqliteSaver.from_conn_string('factory.db') as db_checkpointer:
        builder = build_graph()

        # langgraph will save the graph state at every step in the database
        graph = builder.compile(checkpointer=db_checkpointer)

        # give access to routes and tests
        app.state.db_checkpointer = db_checkpointer
        app.state.graph = graph
        
        yield None


# lifespan represents 1 type of 3 events defined by ASGI
# http, websocket, lifespan
app = FastAPI(title="Software Factory", lifespan=lifespan)