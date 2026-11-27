import unittest

from solution import Solution


class TestSubarraySum(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [1, 1, 1], 2, 2),
            ("example two", [1, 2, 3], 3, 2),
            ("single matching element", [5], 5, 1),
            ("single nonmatching element", [5], 2, 0),
            ("single zero excludes empty subarrays", [0], 0, 1),
            ("zero with nonzero target", [0], 1, 0),
            ("single negative element", [-5], -5, 1),
            ("all zeros count every nonempty range", [0, 0, 0, 0], 0, 10),
            ("overlapping positive ranges", [1, 1, 1, 1], 2, 3),
            ("repeated prefix sums", [1, -1, 1, -1], 0, 4),
            ("negative target", [-1, -1, 1], -1, 3),
            ("cancellation allows longer matching range", [2, -2, 2], 2, 3),
            ("matching interior range", [5, 1, 2, 5], 3, 1),
            ("noncontiguous elements do not form a subarray", [1, 4, 2], 3, 0),
            ("mixed signs and overlapping ranges", [3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
            ("maximum element value", [1000, 1000], 2000, 1),
            ("minimum element value", [-1000, -1000], -2000, 1),
            # ("maximum length with zero target", [0] * 20_000, 0, 200_010_000),
            ("maximum length and target", [1000] * 20_000, 10_000_000, 10_001),
            ("maximum length and minimum target", [-1000] * 20_000, -10_000_000, 10_001),
        ]

        for name, nums, k, expected in test_cases:
            with self.subTest(name=name):
                self.assertEqual(Solution().subarraySum(nums.copy(), k), expected)


if __name__ == "__main__":
    unittest.main()
