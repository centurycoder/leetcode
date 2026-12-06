import unittest

from solution import Solution


class TestNextGreaterElement(unittest.TestCase):
    def test_examples_boundaries_and_ordering(self) -> None:
        test_cases = [
            (
                "example one",
                [4, 1, 2],
                [1, 3, 4, 2],
                [-1, 3, -1],
            ),
            ("example two", [2, 4], [1, 2, 3, 4], [3, -1]),
            ("minimum size and minimum value", [0], [0], [-1]),
            ("strictly increasing sequence", [1, 2, 3], [1, 2, 3, 4], [2, 3, 4]),
            ("strictly decreasing sequence", [3, 2], [5, 4, 3, 2, 1], [-1, -1]),
            ("nearest greater is not the largest", [2], [1, 2, 4, 3], [4]),
            ("equal value is not greater", [3], [3, 2, 4], [4]),
            ("multiple values resolved by one larger value", [1, 3, 2], [1, 2, 3], [2, -1, 3]),
            ("preserve nums1 order", [2, 1], [1, 3, 2], [-1, 3]),
            ("maximum value boundary", [9999, 10000], [0, 9999, 10000], [10000, -1]),
        ]

        for name, nums1, nums2, expected in test_cases:
            with self.subTest(name=name):
                nums1_input = nums1.copy()
                nums2_input = nums2.copy()
                actual = Solution().nextGreaterElement(nums1_input, nums2_input)
                self.assertEqual(actual, expected)
                self.assertEqual(nums1_input, nums1)
                self.assertEqual(nums2_input, nums2)


if __name__ == "__main__":
    unittest.main()
