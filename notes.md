# MVF-Tiny

## ToDo
 - continue to run integration testing to wire everything together

## ToDo - Agents
 - make claude agent options hard coded in and have different claude agents 
 - perhaps have claude core and extend from that for different agents like a class hierarchy
 - complete - using bypass permissions is redundant; use it or allowed tools

## Design Tradeoffs
 - Consider using shell instead of MCP to reduce token use


## Fixes and Enhancements
The MCP config file name for Claude agent is .mcp.json; we can set its explicit location
by passing the mcp_servers argument to the mcp_servers parameter in the class ClaudeAgentOptions.

    mcp_servers = "/workspaces/mvf-tiny/.claude/.mcp.json"

## Issues
FactoryState is marked by ty in the code below.  StageGraph is imported from langgraph.graph.

    builder = StateGraph(FactoryState)

There seems to be a disconnect between these two teams as seen in these two issues.
- https://github.com/astral-sh/ty/issues/2826
- https://github.com/langchain-ai/langgraph/issues/6823

## Reference
- https://fastapi.tiangolo.com/reference/fastapi/


## Notes
 - GH_TOKEN is used by both the github MCP and the command line tool - gh
