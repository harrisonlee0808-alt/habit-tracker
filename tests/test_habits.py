from pathlib import Path
from src.habits import load_habits, save_habits, add_habit, mark_done


def test_add_and_save_load(tmp_path: Path) -> None:
    p = tmp_path / "habits.json"
    habits = []
    h = add_habit(habits, "Drink water")
    save_habits(p, habits)

    loaded = load_habits(p)
    assert len(loaded) == 1
    assert loaded[0].id == h.id
    assert loaded[0].name == "Drink water"


def test_mark_done_sets_last_done() -> None:
    habits = []
    h = add_habit(habits, "Stretch")
    assert h.last_done is None

    updated = mark_done(habits, h.id)
    assert updated.last_done is not None
