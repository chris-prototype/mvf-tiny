# mvf-tiny

## Summary
mvf-tiny is a deconstruction and reduction from [minimum viable factory](https://github.com/ashtilawat/minimum-viable-factory)

## Workflow

### Pre-commit
```mermaid
flowchart LR
    subgraph pre-commit hook
        A[git commit] --> B[ruff check] -->|pass| C[ruff format] -->|pass| D[ty check] -->|pass| E[commit created]
    end
```
