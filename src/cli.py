import argparse
from pathlib import Path

from src.habits import load_habits, save_habits, add_habit, mark_done


DEFAULT_PATH = Path("data/habits.json")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="habit", description="Simple CLI habit tracker")
    sub = p.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add", help="Add a habit")
    add_p.add_argument("name", help='Habit name in quotes, e.g. "Drink water"')

    sub.add_parser("list", help="List habits")

    done_p = sub.add_parser("done", help="Mark habit done today")
    done_p.add_argument("id", type=int, help="Habit id")

    p.add_argument("--data", default=str(DEFAULT_PATH), help="Path to data json file")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    data_path = Path(args.data)

    habits = load_habits(data_path)

    if args.cmd == "add":
        h = add_habit(habits, args.name)
        save_habits(data_path, habits)
        print(f"Added #{h.id}: {h.name}")
        return 0

    if args.cmd == "list":
        if not habits:
            print("No habits yet. Add one with: habit add \"Name\"")
            return 0
        for h in habits:
            status = f"last done: {h.last_done}" if h.last_done else "not done yet"
            print(f"#{h.id}  {h.name}  ({status})")
        return 0

    if args.cmd == "done":
        try:
            h = mark_done(habits, args.id)
        except ValueError as e:
            print(str(e))
            return 1
        save_habits(data_path, habits)
        print(f"Done today: #{h.id} {h.name}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
