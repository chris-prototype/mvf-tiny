print("pipeline_prompt.py is executing ...")


def pipeline_prompt(github_org: str, repo_name: str, repo_full: str, title: str, ticket_id: str) -> str:
    
    return f"""Set up the infrastructure for a new app. Do these steps in order:

## 1. Create or locate the GitHub repo

Use the GitHub MCP to create a repository if `{repo_full}` does not already exist:
- Owner: `{github_org}`
- Name: `{repo_name}`
- Description: `{title} (built by software factory from {ticket_id})`
- Private: false
- Auto-init: true

## 2. Clone into the workspace

In your current working directory (`cwd`):
- If `.git` already exists, pull the latest changes (`git pull`) instead of cloning.
- If the directory is empty, run `git clone https://github.com/{repo_full}.git .`
- If the directory is non-empty and has no `.git`, clone into `{repo_name}` (`git clone https://github.com/{repo_full}.git {repo_name}`).

"""