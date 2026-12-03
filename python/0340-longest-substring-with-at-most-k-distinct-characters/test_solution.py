import unittest

from solution import Solution


class TestLengthOfLongestSubstringKDistinct(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", "eceba", 2, 3),
            ("example two", "aa", 1, 2),
            ("zero distinct characters allowed", "a", 0, 0),
            ("single character", "a", 1, 1),
            ("all distinct characters", "abcdef", 2, 2),
            ("whole string with exactly k distinct", "abcabc", 3, 6),
            ("k exceeds number of distinct characters", "abba", 50, 4),
            ("longest substring at beginning", "aaaabbc", 2, 6),
            ("longest substring at end", "cabbbbb", 2, 6),
            ("longest substring in middle", "zaaabbbcy", 2, 6),
            ("shrink past repeated occurrences", "abaccc", 2, 4),
            ("substring not subsequence", "aXbYaZb", 2, 2),
            ("repeated characters count once", "aabbcc", 2, 4),
            ("retain a repeated character while shrinking", "abbbbbcccd", 2, 8),
            ("character reenters the window", "abcba", 2, 3),
            ("best window survives an invalid suffix", "aabbccdef", 2, 4),
            ("case-sensitive characters", "aAaA", 1, 1),
            ("spaces count as characters", "a a  b", 2, 5),
            ("digits and punctuation", "11!!22", 2, 4),
            ("maximum length with one distinct character", "a" * 50_000, 1, 50_000),
            (
                "maximum length with repeated shrinking",
                "abc" * 16_666 + "ab",
                2,
                2,
            ),
            (
                "maximum length and maximum k",
                "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWX" * 1_000,
                50,
                50_000,
            ),
        ]

        for name, s, k, expected in test_cases:
            with self.subTest(name=name):
                self.assertEqual(
                    Solution().lengthOfLongestSubstringKDistinct(s, k), expected
                )


if __name__ == "__main__":
    unittest.main()
