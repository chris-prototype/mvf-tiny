# mvf-tiny

## Summary
mvf-tiny is a deconstruction and reduction of [minimum viable factory](https://github.com/ashtilawat/minimum-viable-factory)

## Workflow

### Pre-commit - Python
```mermaid
flowchart LR
    subgraph pre-commit hook
        A[git commit] --> B[ruff check] -->|pass| C[ruff format] -->|pass| D[ty check] -->|pass| E[commit created]
    end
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
