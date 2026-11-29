import unittest

from solution import Solution


class TestLongestOnes(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        alternating = [i % 2 for i in range(100_000)]
        test_cases = [
            ("example one", [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2, 6),
            (
                "example two",
                [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1],
                3,
                10,
            ),
            ("single one without flips", [1], 0, 1),
            ("single zero without flips", [0], 0, 0),
            ("single zero with a flip", [0], 1, 1),
            ("all ones leave flips unused", [1, 1, 1, 1], 2, 4),
            ("all zeros without flips", [0, 0, 0, 0], 0, 0),
            ("all zeros with a partial budget", [0, 0, 0, 0], 2, 2),
            ("flip every zero", [0, 0, 0, 0], 4, 4),
            ("mixed array with budget equal to length", [0, 1, 0, 0, 1, 0], 6, 6),
            ("fewer zeros than budget", [1, 0, 1, 0, 1], 3, 5),
            ("longest existing run without flips", [0, 1, 1, 0, 1, 1, 1, 0], 0, 3),
            ("alternating values with two flips", [0, 1, 0, 1, 0, 1, 0], 2, 5),
            ("best interval is a prefix", [1, 1, 0, 1, 0, 0, 0], 1, 4),
            ("best interval is a suffix", [0, 0, 0, 1, 0, 1, 1], 1, 4),
            ("best interval is in the middle", [0, 0, 1, 1, 0, 1, 1, 0, 0], 1, 5),
            ("earlier best survives a shorter suffix", [1, 1, 1, 1, 0, 0, 1, 0], 1, 5),
            ("discard leading ones to release a flip", [1, 1, 0, 1, 1, 0, 1, 1, 1], 1, 6),
            ("maximum length alternating array", alternating, 1, 3),
            ("maximum length and maximum budget", alternating, 100_000, 100_000),
        ]

        for name, nums, k, expected in test_cases:
            with self.subTest(name=name):
                actual = Solution().longestOnes(nums.copy(), k)
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
