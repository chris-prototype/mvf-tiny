from dataclasses import dataclass
from typing import Any


@dataclass
class LinearWebhookFields:
    # level 0
    title: str
    action: str | None

    # level 1
    type: str | None
    ticket_id: str | None
    state_id: str | None
    state_type: str | None
    ticket_identifier_number: int | str | None


def extract_linear_webhook_fields(payload: dict[str, Any]) -> LinearWebhookFields:
    """Extract only the Linear webhook fields needed."""
    data = payload.get("data") or {}
    state = data.get("state") or {}
    return LinearWebhookFields(
        #
        # Level 0 parameters
        #
        # each event has both a type (set in GUI as "Issue") and an action ("create", "update", "delete")
        type=payload.get("type"),
        action=payload.get("action"),
        #
        # Level 1 parameters
        #
        # the title of the issue which can change
        title=data.get("title") or "Untitled",
        # each issue has a unique ID assigned to it by Linear
        ticket_id=data.get("id"),
        # both Linear defined and user defined ticket states have a unique ID in the same form as the issue ID
        state_id=data.get("stateId"),
        # workflow state category (such as "backlog", "started", "completed")
        state_type=state.get("type"),
        # this is the number part of the Linear identifier
        ticket_identifier_number=data.get("number"),
    )
