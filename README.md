# mvf-tiny

## Summary
mvf-tiny is a deconstruction and reduction of [minimum viable factory](https://github.com/ashtilawat/minimum-viable-factory)

## Workflows

### Pre-commit - Python
```mermaid
flowchart LR
    A[git commit] --> B[ruff check] -->|pass| C[ruff format] -->|pass| D[ty check] -->|pass| E[commit created]
```

### Front End Development - React/Vite
```mermaid
flowchart LR
    A[Edit Source Code] --> B[Vite Hot Module Reload]
    B --> C[Live Preview URL]
    A --> D[Commit and Push to Frontend Repo]
    D --> E[GitHub Action Triggered]
    E --> F[Vite Production Build]
    F --> G[Deploy to Static GitHub Site]
    F --> H[Deploy to Backend Server]
```

### Simplified Agent Orchestration - LangGraph
```mermaid
flowchart LR
    A[pm_agent] --> B[architect_agent] --> C[dev_agent] --> D[review_agent] --> E[test_agent] --> F[deploy_agent]
```

### Claude MCP Tool Use
```mermaid
flowchart LR
    A[User request] --> B[Claude reasons]
    B --> C{Need a tool and turns left?}
    C -- Yes --> D[Call tool, read result]
    D --> B
    C -- No --> E[Stop: final answer or max_turns reached]
```

