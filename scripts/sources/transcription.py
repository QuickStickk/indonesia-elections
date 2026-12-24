"""Blocks typed by hand from scanned pages, kept outside Git with the other KPU figures."""
import json
from pathlib import Path

from scripts.sources.candidate_annex import Block, Candidate


def load(path, digests):
    """Return {file name: blocks}. Each entry must name the hash of the file it was read from."""
    path = Path(path)
    if not path.exists():
        return {}
    result = {}
    for name, entry in json.loads(path.read_text(encoding="utf-8")).items():
        if digests.get(name) != entry["sha256"]:
            raise ValueError(f"transcription of {name} was made from a different file")
        result[name] = [
            Block(b["district"], b["party"], b["partyOnly"],
                  [Candidate(*c) for c in b["candidates"]], b["total"])
            for b in entry["blocks"]
        ]
    return result
