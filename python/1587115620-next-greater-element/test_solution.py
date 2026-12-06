import unittest

from solution import Solution


class TestNextLargerElement(unittest.TestCase):
    def test_examples_boundaries_and_tricky_cases(self) -> None:
        test_cases = [
            ("published example one", [1, 3, 2, 4], [3, 4, 4, -1]),
            ("published example two", [6, 8, 0, 1, 3], [8, -1, 1, 3, -1]),
            ("image example", [1, 4, 6, 3, 2, 7], [4, 6, 7, 7, 7, -1]),
            ("single element", [5], [-1]),
            ("strictly decreasing", [8, 6, 2], [-1, -1, -1]),
            ("strictly increasing", [1, 2, 3, 4], [2, 3, 4, -1]),
            ("duplicates need a strictly greater value", [2, 2, 3, 2, 4], [3, 3, 4, 4, -1]),
            ("nearest greater is not necessarily the maximum", [4, 1, 3, 2, 5], [5, 3, 5, 5, -1]),
        ]

        for name, arr, expected in test_cases:
            with self.subTest(name=name):
                input_arr = arr.copy()
                actual = Solution().nextLargerElement(input_arr)
                self.assertEqual(actual, expected)
                self.assertEqual(input_arr, arr)


if __name__ == "__main__":
    unittest.main()
