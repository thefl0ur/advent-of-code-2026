from functools import partial
from itertools import product
from math import floor
from pathlib import Path


def simple_button(input: int, value: int) -> int:
    if input == 0:
        return value

    return int(f"{input}{value}")


def multiplier_button(input: int, value: int) -> int:
    return input * value


def divider_button(input: int, value: int) -> int:
    return floor(input / value)


def replace_button(input: int, src: int, dest: int) -> int:
    return int(str(input).replace(str(src), str(dest)))


def oct_button(input: int) -> int:
    return int(f"{input:o}")


def bksp_button(input: int) -> int:
    if len(str(input)) == 1:
        return 0

    return int(str(input)[:-1])


def loader(path: Path) -> list:
    with open(path, "r") as f:
        return transform(f.readline())


def transform(input: str) -> list:
    buttons = []
    for raw in input.split(" "):
        raw = raw.rstrip("]").lstrip("[")
        if len(raw) == 1:  # simple button
            buttons.append(partial(simple_button, value=int(raw)))

        elif raw.startswith("*"):  # muliplier
            buttons.append(partial(multiplier_button, value=int(raw[1:])))

        elif raw.startswith("/"):  # divider
            buttons.append(partial(divider_button, value=int(raw[1:])))

        elif "->" in raw:  # replacer
            parts = raw.split("->")
            buttons.append(partial(replace_button, src=int(parts[0]), dest=int(parts[1])))

        elif raw == "bksp":  # bksp
            buttons.append(partial(bksp_button))

        elif raw == "oct":  # oct
            buttons.append(partial(oct_button))
    return buttons


def calculate(buttons: list) -> int:
    value = 0
    for button in buttons:
        if value == 0 and button.func is divider_button:
            return 0  # invalid op - division by zero

        value = button(input=value)

    return value


def part1(buttons: list) -> int:
    max_size = 3
    values = []
    candidates = []
    while max_size > 0:
        candidates.extend(product(buttons, repeat=max_size))
        max_size -= 1

    for candidate in candidates:
        values.append(calculate(candidate))
    return sum(set(values))
