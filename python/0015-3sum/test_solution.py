import unittest

from solution import Solution


class TestThreeSum(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
            ("example two", [0, 1, 1], []),
            ("example three", [0, 0, 0], [[0, 0, 0]]),
            ("all positive", [1, 2, 3, 4], []),
            ("all negative", [-4, -3, -2, -1], []),
            ("three distinct values", [1, -1, 0], [[-1, 0, 1]]),
            ("repeated negative value", [-1, -1, 2], [[-1, -1, 2]]),
            ("repeated positive value", [-2, 1, 1], [[-2, 1, 1]]),
            ("cannot reuse an index", [-2, 1, 3], []),
            ("duplicate triplets", [-2, -2, 0, 0, 2, 2], [[-2, 0, 2]]),
            (
                "multiple triplets",
                [-2, -1, 0, 1, 2, 3],
                [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]],
            ),
            (
                "value boundaries",
                [-100000, 0, 100000, -100000, 100000],
                [[-100000, 0, 100000]],
            ),
            ("maximum length all zeros", [0] * 3000, [[0, 0, 0]]),
        ]

        for name, nums, expected in test_cases:
            with self.subTest(name=name):
                result = Solution().threeSum(nums)
                self.assertIsInstance(result, list)
                for triplet in result:
                    self.assertIsInstance(triplet, list)
                    self.assertEqual(len(triplet), 3)
                # Preserve duplicates while ignoring triplet and result order.
                self.assertEqual(
                    sorted(tuple(sorted(triplet)) for triplet in result),
                    sorted(tuple(sorted(triplet)) for triplet in expected),
                )


if __name__ == "__main__":
    unittest.main()
