from pathlib import Path


def loader(path: Path) -> list[str]:
    with open(path, "r") as f:
        return f.read().splitlines()


def find_rects(data, x, y):
    max_x = len(data[0]) - x
    max_y = len(data) - y
    max_size = min(max_x, max_y)
    count = 0

    for inc in range(1, max_size):
        corners = [(x, y), (x + inc, y), (x, y + inc), (x + inc, y + inc)]
        if all([data[corner[0]][corner[1]] == "#" for corner in corners]):
            count += 1

    return count


def part1(data: list[str]) -> int:
    width = len(data[0])
    height = len(data)
    rect = 0
    for x in range(0, width):
        for y in range(0, height):
            if data[x][y] != "#":
                continue
            rect += find_rects(data, x, y)
    return rect
