# MVF-Tiny

## ToDo
 - make some Claude agent options hard coded in and have different Claude agents 
 - claude core and build claude skills from them; perhaps like a class hierarchy


## Design Tradeoffs

 - Consider using the shell instead of MCP to reduce token use


## Fixes / Enhancements

The MCP config file name for Claude agent is .mcp.json; we can set its explicit location
by passing the mcp_servers argument to the mcp_servers parameter in the class ClaudeAgentOptions.

    mcp_servers = "/workspaces/mvf-tiny/.claude/.mcp.json"

## External Issues

FactoryState is marked by ty in the code below.  StageGraph is imported from langgraph.graph.

    builder = StateGraph(FactoryState)

There seems to be a disconnect between these two teams as seen in these two issues.
- https://github.com/astral-sh/ty/issues/2826
- https://github.com/langchain-ai/langgraph/issues/6823

## Reference

- https://fastapi.tiangolo.com/reference/fastapi/
