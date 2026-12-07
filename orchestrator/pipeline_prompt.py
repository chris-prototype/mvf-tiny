def build_infra_prompt(
    github_org: str,
    repo_name: str,
    repo_full: str,
    title: str,
    ticket_id: str,
) -> str:
    return f"""Set up the infrastructure for a new app. Do these steps in order:

## 1. Create GitHub repo

Use the GitHub MCP to create a new repository:
- Owner: `{github_org}`
- Name: `{repo_name}`
- Description: `{title} (built by software factory from {ticket_id})`
- Private: false
- Auto-init: true (so it has a default branch)

Then clone it: `git clone https://github.com/{repo_full}.git .`

If the repo already exists, just clone it.