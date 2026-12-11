import unittest

from aoc.day05 import calculate, part1, transform


class TestDay05(unittest.TestCase):
    def test_single_line(self):
        cases = (
            ("[9] [oct] [bksp] ", 1),
            ("[9] [/2] [/2] ", 2),
            ("[9] [/2] ", 4),
            ("[9] [oct] [/2] ", 5),
            ("[9] [*9] [bksp] ", 8),
            ("[9]", 9),
            ("[9] [oct] ", 11),
            ("[9] [oct] [oct] ", 13),
            ("[9] [/2] [*9] ", 36),
            ("[9] [*9] [/2] ", 40),
            ("[9] [9] [/2] ", 49),
            ("[9] [*9] ", 81),
            ("[9] [*9] [1->9] ", 89),
            ("[9] [9] ", 99),
            ("[9] [oct] [9] ", 119),
            ("[9] [*9] [oct] ", 121),
            ("[9] [9] [oct] ", 143),
            ("[9] [*9] [*9] ", 729),
            ("[9] [*9] [9] ", 819),
            ("[9] [9] [*9] ", 891),
            ("[9] [9] [9] ", 999),
        )
        for data, expected in cases:
            with self.subTest(data=data):
                buttons = transform(data)
                self.assertEqual(calculate(buttons), expected)

    def test_part_1(self):
        buttons = transform("[9] [*9] [/2] [1->9] [oct] [bksp]")
        self.assertEqual(part1(buttons), 4268)


if __name__ == "__main__":
    unittest.main()
