from collections import Counter
from math import prod
from pathlib import Path


def loader(path: Path) -> Counter:
    with open(path, "r") as f:
        return Counter([int(x) for x in f.readlines()])


def part1(cntr: Counter) -> int:
    values = [k for k, _ in cntr.most_common(3)]
    return prod(values)


def part2(cntr: Counter) -> int:
    values = [k for k, _ in cntr.most_common()[-3:]]
    return prod(values)


__all__ = ("part1", "part2", "loader")
