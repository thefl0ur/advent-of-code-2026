import unittest

from aoc.day04 import get_pattern_size, part1


class TestDay04Part1(unittest.TestCase):
    CASES = [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ]

    EXTRA_CASES = [
        ("????r?o?", 3),
        ("o???b?g", 5),
        ("??oyo??v", 6),
        ("??b?g", 3),
        ("??v?gg??", 4),
        ("yrrorrrrrrrrrrrrrrrrrrrrrrrrrrrrr?", 33),
        ("rb", 2),
        ("????bgy", 3),
        ("bvb", 2),
        ("gbbrgg", 5),
        ("ygory", 4),
        ("o?rr???", 4),
        ("rrrrrrrb?", 8),
        ("r?b", 3),  # <- THIS ONE BAD BOY HELPS ME
        ("rrrrrrrb", 8),  # <- THIS ONE BAD BOY HELPS ME
    ]

    def test_lines(self):
        for data, expected in self.CASES:
            with self.subTest(data=data):
                self.assertEqual(get_pattern_size(data), expected)

    def test_part1(self):
        self.assertEqual(part1([x[0] for x in self.CASES]), 16)

    def test_lines_extra(self):
        for data, expected in self.EXTRA_CASES:
            with self.subTest(data=data):
                self.assertEqual(get_pattern_size(data), expected)

    def test_part2(self):
        barcode = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        self.assertEqual(get_pattern_size(barcode), 16)


if __name__ == "__main__":
    unittest.main()
