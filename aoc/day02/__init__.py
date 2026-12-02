from pathlib import Path

class CirularList:
    def __init__(self):
        self.mapping = {k: v for k, v in zip("roygbv", range(1, 7))}
        self.max = 6
        self.current = "r"

    def goto(self, target) -> int:
        if target == self.current:
            value = self.max
        elif self.mapping[target] > self.mapping[self.current]:
            value = self.mapping[target] - self.mapping[self.current]
        else:
            value = self.max - self.mapping[self.current] + self.mapping[target]

        self.current = target
        return value


def loader(path: Path) -> list[str]:
    with open(path, "r") as f:
        return list(f.readline())


def part1(data: list[str]) -> int:
    cl = CirularList()
    sum = 0
    for target in data:
        sum += cl.goto(target)

    return sum
