from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def loader(path: Path) -> list[str]:
    with open(path, "r") as f:
        return f.read().splitlines()


def part1(lines: list[str]) -> int:
    result = 0
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(get_pattern_size, line) for line in lines]
        for future in as_completed(futures):
            result += future.result()

    return result


def part2(lines: list[str]) -> int:
    return get_pattern_size("".join(lines))


def get_pattern_size(line: str) -> int:
    if all([char == "?" for char in line]):
        return 1
    if sum([1 if char != "?" else 0 for char in line]) == 1:
        return 1

    # breakpoint()
    min_size = len(set([x for x in line if x != "?"]))
    for possible in range(min_size, len(line) + 1):
        tmp_data = {}
        found = True
        for pos, char in enumerate(line):
            if char == "?":
                continue

            value = pos % possible
            if value not in tmp_data:
                tmp_data[value] = char
            elif tmp_data[value] != char:
                found = False
                break
        if found:
            return possible

    return min_size
