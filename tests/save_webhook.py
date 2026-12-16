# python libraries
import json

# external libraries
import uvicorn
from fastapi import FastAPI, Request

app = FastAPI()


def save_to_file(payload):
    with open("webhook.json", "w") as f:
        json.dump(payload, f, indent=2)


@app.post("/webhook/linear")
async def test_webhook(request: Request):
    payload = await request.json()
    print("test_webhook: webhook received ...")
    save_to_file(payload)
    return {"ok": True}


# set port 8000 from private to public in the Ports tab
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
