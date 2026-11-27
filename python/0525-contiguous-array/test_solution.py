import unittest

from solution import Solution


class TestFindMaxLength(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [0, 1], 2),
            ("example two", [0, 1, 0], 2),
            ("example three", [0, 1, 1, 1, 1, 1, 0, 0, 0], 6),
            ("single zero", [0], 0),
            ("single one", [1], 0),
            ("all zeros", [0, 0, 0, 0], 0),
            ("all ones", [1, 1, 1, 1], 0),
            ("entire array is balanced", [1, 0, 1, 0], 4),
            ("balanced subarray after an unbalanced prefix", [0, 0, 1, 1, 0], 4),
            ("unbalanced whole array with a balanced prefix", [1, 1, 0, 0, 0], 4),
            ("repeated balanced blocks", [1, 0, 0, 1, 1, 0], 6),
            ("maximum length", [0, 1] * 50_000, 100_000),
        ]

        for name, nums, expected in test_cases:
            with self.subTest(name=name):
                self.assertEqual(Solution().findMaxLength(nums), expected)


if __name__ == "__main__":
    unittest.main()
