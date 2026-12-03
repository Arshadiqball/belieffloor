"""A memory is kept only when its confidence meets the floor."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['beliefstore']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import beliefstore

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, key, text, confidence, confirmed_at, source, floor):
    db = {}
    beliefstore.remember(db, key, text, confidence, confirmed_at, source)
    row = beliefstore.use(db, key)
    if row["confidence"] < floor:
        return _refuse("below floor")
    return _keep(directory, row["text"])
