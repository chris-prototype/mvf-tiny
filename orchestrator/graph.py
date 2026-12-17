print("graph.py is executing ...")

from typing import Annotated, TypedDict

from langgraph.graph import END, StateGraph


def _last(a: str, b: str) -> str:
    return b if b else a


class FactoryState(TypedDict):
    ticket_id: Annotated[str, _last]
    title: Annotated[str, _last]
    current_state: Annotated[str, _last]


def pm_agent(state: FactoryState) -> dict:
    print("function run: pm_agent ")
    return {}


def gate_1(state: FactoryState) -> dict:
    return {}


def build_graph() -> StateGraph:

    # submitted issues to both ty and langgraph for this
    builder = StateGraph(FactoryState)  # ty: ignore[invalid-argument-type]
    # nodes
    builder.add_node("pm_agent", pm_agent)
    builder.add_node("gate_1", gate_1)

    # edges
    builder.set_entry_point("pm_agent")
    builder.add_edge("pm_agent", "gate_1")
    builder.add_edge("gate_1", END)

    return builder
