import unittest

from solution import Solution


class TestTwoSum(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [2, 7, 11, 15], 9, [1, 2]),
            ("example two", [2, 3, 4], 6, [1, 3]),
            ("example three", [-1, 0], -1, [1, 2]),
            ("minimum length equal values", [2, 2], 4, [1, 2]),
            ("two zeros at distinct indices", [-5, 0, 0, 8], 0, [2, 3]),
            ("duplicates outside the pair", [1, 1, 3, 4], 7, [3, 4]),
            ("cannot reuse the middle element", [1, 3, 4, 5], 6, [1, 4]),
            ("all negative", [-10, -7, -3, -1], -11, [1, 4]),
            ("pair in the middle", [-8, -3, 1, 4, 10], 5, [3, 4]),
            ("pair at the end", [1, 2, 4, 9], 13, [3, 4]),
            ("both ends must be discarded", [-9, -4, 1, 2, 6, 15], 2, [2, 5]),
            ("value boundaries", [-1000, -2, 0, 7, 1000], 0, [1, 5]),
            ("minimum target", [-1000, -800, -200, 50], -1000, [2, 3]),
            ("maximum target", [-50, 200, 800, 1000], 1000, [2, 3]),
            (
                "maximum length",
                [-1000] * 29998 + [499, 501],
                1000,
                [29999, 30000],
            ),
        ]

        for name, numbers, target, expected in test_cases:
            with self.subTest(name=name):
                result = Solution().twoSum(numbers.copy(), target)
                self.assertIsInstance(result, list)
                self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
