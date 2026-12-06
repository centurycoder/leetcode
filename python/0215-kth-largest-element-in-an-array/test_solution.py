import unittest

from solution import Solution


class TestFindKthLargest(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [3, 2, 1, 5, 6, 4], 2, 5),
            ("example two", [3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
            ("single element", [7], 1, 7),
            ("largest element", [3, 2, 1, 5, 6, 4], 1, 6),
            ("smallest element", [3, 2, 1, 5, 6, 4], 6, 1),
            ("all values equal", [4, 4, 4, 4], 3, 4),
            ("duplicate counts toward rank", [2, 2, 3, 1], 3, 2),
            ("all negative values", [-5, -1, -3, -2], 2, -2),
            ("negative duplicate at requested rank", [-10, 0, -10, 5], 3, -10),
            ("ascending order", [-2, -1, 0, 1, 2], 4, -1),
            ("descending order", [9, 7, 5, 3], 2, 7),
            ("maximum value boundary", [-10000, 10000, 0], 1, 10000),
            ("minimum value boundary", [-10000, 10000, 0], 3, -10000),
            ("maximum array length", list(range(-50000, 50000)), 50000, 0),
        ]

        for name, nums, k, expected in test_cases:
            with self.subTest(name=name):
                result = Solution().findKthLargest(nums.copy(), k)
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
