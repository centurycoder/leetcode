import unittest

from solution import Solution


class TestLengthOfLongestSubstring(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", "abcabcbb", 3),
            ("example two", "bbbbb", 1),
            ("example three: substring not subsequence", "pwwkew", 3),
            ("empty string", "", 0),
            ("single character", "a", 1),
            ("all distinct", "abcdef", 6),
            ("repeat outside current substring", "abba", 2),
            ("overlapping candidates", "dvdf", 3),
            ("longer candidate after repeats", "tmmzuxt", 5),
            ("longest substring at beginning", "abcdeaaaa", 5),
            ("longest substring at end", "aaaaabcde", 5),
            ("single space", " ", 1),
            ("repeated spaces", "   ", 1),
            ("space is a character", "a b a", 3),
            ("case-sensitive characters", "aAbBcC", 6),
            ("letters digits symbols and space", "aA1! a", 5),
            ("adjacent duplicate", "aab", 2),
            ("maximum length with one distinct character", "a" * 50_000, 1),
            ("maximum length with periodic repeats", "abcde" * 10_000, 5),
        ]

        for name, s, expected in test_cases:
            with self.subTest(name=name):
                self.assertEqual(Solution().lengthOfLongestSubstring(s), expected)


if __name__ == "__main__":
    unittest.main()
