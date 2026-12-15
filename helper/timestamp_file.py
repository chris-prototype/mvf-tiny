from datetime import datetime, timedelta
from pathlib import Path


def timestamp_file(result: str, prefix: str):
    ts = datetime.now() - timedelta(hours=6)
    Path("..", "logs").mkdir(exist_ok=True)
    Path("..", "logs", f"{prefix}{ts:%Y_%m_%d_%H_%M_%S}.md").write_text(
        result, encoding="utf-8"
    )
