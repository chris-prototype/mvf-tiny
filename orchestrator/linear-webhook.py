from dataclasses import dataclass
from typing import Any


@dataclass
class LinearWebhookFields:
    event_type: str | None
    event_action: str | None
    issue_id: str | None
    state_id: str | None
    issue_identifier_number: int | str | None
    issue_title: str


def extract_linear_webhook_fields(payload: dict[str, Any]) -> LinearWebhookFields:
    """Extract only the Linear webhook fields needed."""
    data = payload.get("data") or {}
    return LinearWebhookFields(
        
        #
        # Level 0 parameters
        #

        # each event has both a type (set in GUI as "Issue") and an action ("create", "update", "delete")
        event_type=payload.get("type"),
        event_action=payload.get("action"),

        #
        # Level 1 parameters
        #

        # each issue has a unique ID assigned to it by Linear
        issue_id=data.get("id"),

        # both Linear defined and user defined ticket states have a unique ID in the same form as the issue ID
        state_id=data.get("stateId"),

        # this is the number part of the Linear identifier
        issue_identifier_number=data.get("number"),

        # the title of the issue which can change
        issue_title=data.get("title") or "Untitled",
    )
