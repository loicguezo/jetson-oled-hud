import json
from functools import cache
from pathlib import Path


@cache
def load_mode(mode: str) -> dict:
    return json.loads(Path(mode).read_text(encoding="utf-8"))
