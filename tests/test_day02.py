import unittest

from aoc.day02 import part1, part2


class TestDay02Part1(unittest.TestCase):
    def test_examples(self):
        cases = [
            ("obbvb", 16),
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ]
        for data, expected in cases:
            with self.subTest(data=data):
                self.assertEqual(part1(list(data)), expected)


class TestDay02Part2(unittest.TestCase):
    def test_examples(self):
        cases = [
            ("rybryb", 32),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ]
        for data, expected in cases:
            with self.subTest(data=data):
                self.assertEqual(part2(list(data)), expected)


if __name__ == "__main__":
    unittest.main()
