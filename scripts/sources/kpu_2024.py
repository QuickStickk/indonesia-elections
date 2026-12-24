"""Download the locked KPU files into an ignored cache. Files are never committed."""
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCK = ROOT / "data" / "sources" / "kpu-2024.lock.json"
CACHE = ROOT / "research-cache" / "kpu-2024"


def verify(path, entry):
    content = Path(path).read_bytes()
    if len(content) != entry["bytes"] or hashlib.sha256(content).hexdigest() != entry["sha256"]:
        raise ValueError(f"{Path(path).name} does not match the source lock")


def fetch():
    """Return {file name: path}, downloading only what is missing."""
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    CACHE.mkdir(parents=True, exist_ok=True)
    paths = {}
    for entry in lock["files"]:
        path = CACHE / entry["name"]
        if not path.exists():
            request = urllib.request.Request(
                lock["baseUrl"] + entry["name"], headers={"User-Agent": "election-atlas-build"}
            )
            with urllib.request.urlopen(request, timeout=300) as response:
                partial = path.with_suffix(".part")
                partial.write_bytes(response.read())
                partial.replace(path)
        verify(path, entry)
        paths[entry["name"]] = path
    return paths
