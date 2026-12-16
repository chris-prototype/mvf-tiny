import re

from orchestrator.graph import FactoryState


def slugify(title: str) -> str:
    """Turn a ticket title into a valid GitHub repo name."""
    slug = title.lower().strip()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug[:30] or "app-automated"


initial: FactoryState = {
    "ticket_id": "ticket_id",
    "title": "title",
    "current_state": "current_state",
}
