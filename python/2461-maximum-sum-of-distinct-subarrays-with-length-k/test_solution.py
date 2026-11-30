import unittest

from solution import Solution


class TestMaximumSubarraySum(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [1, 5, 4, 2, 9, 9, 9], 3, 15),
            ("example two", [4, 4, 4], 3, 0),
            ("single minimum value", [1], 1, 1),
            ("single maximum value", [100_000], 1, 100_000),
            ("unit window allows duplicates elsewhere", [4, 4, 9, 2, 9], 1, 9),
            ("whole array distinct", [4, 1, 3, 2], 4, 10),
            ("whole array with nonadjacent duplicate", [1, 2, 1], 3, 0),
            ("best window at beginning", [9, 8, 1, 2], 2, 17),
            ("best window in interior", [1, 8, 9, 2], 2, 17),
            ("best window at end", [1, 2, 8, 9], 2, 17),
            ("larger sum with duplicates is ineligible", [1, 2, 100_000, 100_000], 3, 100_003),
            ("alternating duplicates prevent every full window", [1, 2, 1, 2, 1], 3, 0),
            ("duplicate frequency drops from three to one", [5, 5, 5, 1, 2], 3, 8),
            ("nonadjacent duplicate eventually leaves", [5, 1, 5, 2, 3], 3, 10),
            ("incoming value equals outgoing value", [1, 2, 3, 1], 3, 6),
            ("outgoing duplicate still has one occurrence", [2, 1, 2, 3], 3, 6),
            ("valid windows separated by invalid windows", [1, 2, 3, 3, 4, 5], 3, 12),
            ("noncontiguous distinct values cannot be combined", [9, 1, 1, 8], 3, 0),
            ("length must be exactly k", [1, 2, 3, 4], 2, 7),
            ("tied overlapping valid windows", [3, 2, 1, 3, 2], 3, 6),
            ("opposite element bounds in one window", [1, 100_000], 2, 100_001),
            ("maximum length and sum beyond signed 32-bit", list(range(1, 100_001)), 100_000, 5_000_050_000),
            ("maximum length with no valid window", [100_000] * 100_000, 2, 0),
            ("maximum length with only final window valid", [1] * 99_998 + [99_999, 100_000], 3, 200_000),
        ]

        for name, nums, k, expected in test_cases:
            with self.subTest(name=name):
                actual = Solution().maximumSubarraySum(nums.copy(), k)
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
