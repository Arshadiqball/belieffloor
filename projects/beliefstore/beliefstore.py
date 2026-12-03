"""beliefstore — memories carry confidence and a confirmation date."""
from __future__ import annotations

import re

_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def remember(db: dict, key: str, text: str, confidence: float, confirmed_at: str, source: str) -> None:
    if not key.strip() or not text.strip() or not source.strip():
        raise ValueError("key, text, and source required")
    if not 0 <= confidence <= 1:
        raise ValueError("confidence must be between 0 and 1")
    if not _DATE.match(confirmed_at):
        raise ValueError("confirmed_at must be YYYY-MM-DD")
    db[key] = {"text": text.strip(), "confidence": confidence, "confirmed_at": confirmed_at, "source": source.strip()}


def use(db: dict, key: str) -> dict:
    row = db[key]
    return {"text": row["text"], "confidence": row["confidence"], "confirmed_at": row["confirmed_at"], "source": row["source"]}
