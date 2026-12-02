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

    def set_current(self, new_current):
        self.current = new_current


def loader(path: Path) -> list[str]:
    with open(path, "r") as f:
        return list(f.readline())


def part1(data: list[str]) -> int:
    cl = CirularList()
    sum = 0
    for target in data:
        sum += cl.goto(target)

    return sum


def rearrange(original_data) -> list[str]:
    data = []
    available = set(original_data)
    cl = CirularList()
    current = "r"
    while available:
        candidates = {}
        for x in available:
            cl.set_current(current)
            candidates[x] = cl.goto(x)

        next_ = max(candidates, key=candidates.get)
        data.extend([next_] * original_data.count(next_))
        available.remove(next_)
    return data


def part2(data: list[str]) -> int:
    data = rearrange(data)

    return part1(data)
