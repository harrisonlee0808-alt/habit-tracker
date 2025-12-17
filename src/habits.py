from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
from typing import List, Optional


@dataclass
class Habit:
    id: int
    name: str
    created: str
    last_done: Optional[str] = None


def today_str() -> str:
    return date.today().isoformat()


def load_habits(path: Path) -> List[Habit]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Habit(**item) for item in raw]


def save_habits(path: Path, habits: List[Habit]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = [asdict(h) for h in habits]
    path.write_text(json.dumps(raw, indent=2), encoding="utf-8")


def add_habit(habits: List[Habit], name: str) -> Habit:
    next_id = (max((h.id for h in habits), default=0) + 1)
    habit = Habit(id=next_id, name=name.strip(), created=today_str())
    habits.append(habit)
    return habit


def mark_done(habits: List[Habit], habit_id: int) -> Habit:
    for h in habits:
        if h.id == habit_id:
            h.last_done = today_str()
            return h
    raise ValueError(f"No habit with id={habit_id}")
