from pathlib import Path

import requests


def load_bytes(location: str) -> bytes:
    # determine if the “location” is a URL (starts with http:// or https://)
    if location.startswith(("http://", "https://")):
        resp = requests.get(location)
        resp.raise_for_status()
        return resp.content
    else:
        # treat as local filesystem path
        p = Path(location)
        with p.open("rb") as f:
            return f.read()
