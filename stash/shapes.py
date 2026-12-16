# verified output from Linear API, compare to webhook data
LINEAR_ISSUES_SHAPE = {
    "data": {
        "issues": {
            "nodes": [
                {
                    "id": "d96ae94c-2f08-47ad-ace9-a8e5230bf181",
                    "identifier": "TES-5",
                    "title": 'Create minimal "Hello World" web application',
                }
            ]
        }
    }
}

# Assumed
FACTORY_STATE_SHAPE = {
    "ticked_id": "d96ae94c-2f08-47ad-ace9-a8e5230bf181",
    "title": 'Create minimal "Hello World" web application',
}
