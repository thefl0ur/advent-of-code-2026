import importlib
import sys

from pathlib import Path


DATA_ROOT = Path(__file__).resolve().parents[1] / "inputs"


def solve(day: int):
    day_formatted = str(day).rjust(2, "0")
    data_path = DATA_ROOT / f"day{day_formatted}.data"
    mod_name = f"aoc.day{day_formatted}"

    print(f"Day {day}")
    try:
        mod = importlib.import_module(mod_name)
    except ModuleNotFoundError:
        print(" 1: -")
        print(" 2: -")
        return

    data = getattr(mod, "loader")(data_path)

    for part in (1, 2):
        solver = getattr(mod, f"part{part}", None)
        if not solver:
            print(f" {part}: -")
        else:
            print(solver(data))


if __name__ == "__main__":
    args = sys.argv[1:]

    days = [int(a) for a in args if a.isdigit()] or range(1, 13)
    for day in days:
        solve(day)
