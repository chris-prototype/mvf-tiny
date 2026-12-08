print("config.py is executing ...")

import os
import logging
from pathlib import Path


# Directories
MEMORY_DIR = Path("memory")
AUDIT_DIR = Path("audit")
TEMPLATE_PATH = MEMORY_DIR / "_template.md"
SKILLS_DIR = Path(".claude/skills")
DB_PATH = "database/factory.db"


# Secrets - check, check, 
LINEAR_API_KEY = os.getenv("LINEAR_API_KEY", "")
LINEAR_WEBHOOK_SECRET = os.getenv("LINEAR_WEBHOOK_SECRET", "")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")


# More
GITHUB_ORG = os.getenv("GITHUB_ORG", "chris-prototype")
WORKSPACE_DIR = Path("/workspaces/mvf-tiny/workspaces")
# WORKSPACE_DIR = Path("/app/workspace")


# Timeouts
AGENT_TIMEOUT = 1800  # 30 minutes — per individual agent session
PIPELINE_TIMEOUT = 4 * 60 * 60  # 4 hours — overall safety cap for a graph run


# Logging
logger = logging.getLogger("factory")
logging.basicConfig(level=logging.INFO)