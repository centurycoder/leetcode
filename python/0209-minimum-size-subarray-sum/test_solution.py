import unittest

from solution import Solution


class TestMinSubArrayLen(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", 7, [2, 3, 1, 2, 4, 3], 2),
            ("example two", 4, [1, 4, 4], 1),
            ("example three", 11, [1, 1, 1, 1, 1, 1, 1, 1], 0),
            ("minimum target and array size", 1, [1], 1),
            ("single maximum value equals target", 10000, [10000], 1),
            ("single value exceeds target", 3, [4], 1),
            ("single value below target", 2, [1], 0),
            ("whole array exactly reaches target", 10, [1, 2, 3, 4], 4),
            ("whole array below target", 11, [1, 2, 3, 4], 0),
            ("sum exceeds target without exact match", 7, [4, 4, 4], 2),
            ("duplicates reach inclusive threshold", 6, [2, 2, 2, 2], 3),
            ("shortest window at start", 8, [4, 4, 1, 1], 2),
            ("shortest window at end", 8, [1, 1, 4, 4], 2),
            ("shortest window in middle", 8, [1, 4, 4, 1], 2),
            ("remove several leading values", 7, [1, 1, 1, 1, 7], 1),
            ("large separated values require contiguity", 10, [5, 1, 1, 1, 5], 5),
            ("later window improves initial answer", 11, [1, 2, 3, 4, 5], 3),
            ("multiple equally short windows", 5, [2, 3, 1, 2, 3], 2),
            ("maximum length requires every unit value", 100000, [1] * 100000, 100000),
            (
                "maximum target equals maximum possible sum",
                1000000000,
                [10000] * 100000,
                100000,
            ),
            (
                "maximum target exceeds large array sum",
                1000000000,
                [10000] * 99999,
                0,
            ),
        ]

        for name, target, nums, expected in test_cases:
            with self.subTest(name=name):
                result = Solution().minSubArrayLen(target, nums.copy())
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
