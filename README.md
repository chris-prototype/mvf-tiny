MVF Tiny is a Python implementation of a minimum viable factory.

Pre-Commit Workflow

```mermaid
flowchart LR
    A[git commit] --> B[Pre-commit Hook]
    B --> C[ruff check & format]
    C -->|Pass| D[Commit Created]
    C -->|Fail| E[Fix Issues & Re-stage]
    E --> A
```
