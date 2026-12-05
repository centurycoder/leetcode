import unittest

from solution import Solution


class TestHappyNumber(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", 19, True),
            ("example two", 2, False),
            ("minimum input already happy", 1, True),
            ("single digit reaches one after several steps", 7, True),
            ("starts in an unhappy cycle", 4, False),
            ("reaches one immediately", 10, True),
            ("largest valid power of ten", 1000000000, True),
            ("internal zero does not imply happiness", 101, False),
            ("sum of squares rather than sum of digits", 23, True),
            ("repeated digits unhappy", 11, False),
            ("repeated digits happy", 1111111, True),
            ("multi step happy number with repeated digits", 998, True),
            ("large happy input", 2000000003, True),
            ("maximum input", 2147483647, False),
        ]

        for name, n, expected in test_cases:
            with self.subTest(name=name):
                result = Solution().isHappy(n)
                self.assertIs(result, expected)


if __name__ == "__main__":
    unittest.main()
