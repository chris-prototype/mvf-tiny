import asyncio

import pytest
from fastapi import FastAPI

from orchestrator.start import lifespan

app = FastAPI()


# pytest counts test_ as one test
# integration test
@pytest.mark.asyncio
async def test_lifespan():

    # yield from lifespan produces yielded
    async with lifespan(app) as yielded:
        print("lifespan started: ", yielded)

        # test graph exists and has more than one node
        assert app.state.graph is not None
        assert len(app.state.graph.get_graph().nodes) > 0

        # test db_checkpointer exists
        assert app.state.db_checkpointer is not None
        print("nodes", list(app.state.graph.get_graph().nodes))
    print("lifespan ended: ")


if __name__ == "__main__":
    asyncio.run(test_lifespan())
