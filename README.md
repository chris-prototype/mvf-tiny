MVF Tiny is a Python implementation of a minimum viable factory.

Pre-Commit Workflow

flowchart LR
    subgraph pre-commit hook
        A[git commit] --> B[ruff check] -->|pass| C[ruff format] -->|pass| D[ty check] -->|pass| E[commit created]
    end

