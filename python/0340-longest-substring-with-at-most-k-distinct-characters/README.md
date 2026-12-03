# 340. Longest Substring with At Most K Distinct Characters

**Difficulty:** Medium  
**LeetCode:** https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/

## Problem

Given a string `s` and an integer `k`, return the length of the longest contiguous substring of `s` containing at most `k` distinct characters. Repeated occurrences of a character count as one distinct character. A subsequence is not a substring: characters cannot be skipped.

When `k == 0`, the answer is `0`. Character comparisons are case-sensitive, and spaces count as characters.

### Constraints

- `1 <= len(s) <= 50_000`.
- `0 <= k <= 50`.
- The published constraints do not restrict the character alphabet.

### Published examples

| Input | Output | Explanation |
| --- | --- | --- |
| `s = "eceba", k = 2` | `3` | `"ece"` contains two distinct characters. |
| `s = "aa", k = 1` | `2` | The entire string contains one distinct character. |

## Python API

```python
class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        pass
```

Return an integer length, not a substring. No imports, structural types, or fixtures are required. The input string is immutable.

## Run tests

From `python/0340-longest-substring-with-at-most-k-distinct-characters/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` imports this problem's practice source rather than another problem's `solution.py`.

**The practice method intentionally contains only `pass`. Tests will fail with `None` instead of the expected integer until you implement it.** Tests call `solution.py`, not the reference code below.

The 22 named cases cover both published examples, minimum input length, `k == 0`, `k == 50`, fewer than and exactly `k` distinct characters, repeated characters, character eviction and reentry, contiguous rather than subsequence answers, longest substrings at different positions, case sensitivity, spaces, digits, punctuation, and the 50,000-character upper boundary. Each case uses a fresh `Solution` instance.

### Statement and API sources

The [canonical LeetCode page](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) returned HTTP 403 during generation. The [statement and Python-signature mirror](https://github.com/doocs/leetcode/blob/main/solution/0300-0399/0340.Longest%20Substring%20with%20At%20Most%20K%20Distinct%20Characters/README_EN.md) supplies the problem number, title, Medium difficulty, examples, constraints, and method signature.

---

## Standard solution

**Spoilers below.** This complete implementation is a drop-in replacement for `solution.py`; the practice source remains empty.

### Approach and correctness

Maintain a sliding window with a frequency dictionary for its characters. Extend its right boundary by one character at a time. While the dictionary contains more than `k` distinct characters, remove one occurrence at the left boundary and advance that boundary. Delete a dictionary entry when its count becomes zero. Once the window is valid, record its length if it is the largest seen.

The dictionary always represents exactly the characters in the current window. Removing characters from the left cannot increase the number of distinct characters, so shrinking restores validity. Any starting position discarded while shrinking produced an invalid window; extending that same window later cannot make it valid. Therefore, after shrinking, the retained window is the longest valid substring ending at the current right boundary. Taking the maximum over every right boundary yields the global optimum. With `k == 0`, every newly added character is removed, so all recorded lengths are zero.

```python
class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        longest = 0

        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1

            while len(counts) > k:
                left_char = s[left]
                counts[left_char] -= 1
                if counts[left_char] == 0:
                    del counts[left_char]
                left += 1

            longest = max(longest, right - left + 1)

        return longest
```

### Complexity

Let `n = len(s)`.

- **Time:** Expected `O(n)` with constant-time dictionary operations. Each character enters the window once and leaves at most once; both boundaries move only forward.
- **Auxiliary space:** `O(min(n, k + 1))` dictionary entries. The window has at most `k` distinct characters after shrinking and may temporarily have `k + 1` after an insertion. The `+ 1` also accounts for `k == 0`.
- **Output space:** `O(1)` for the returned integer. No substrings are copied, no sorting or recursion is used, and the input is not mutated.

## Observed verification

- The empty practice source loaded successfully; all 22 named cases failed because the method returned `None`, as expected.
- The standard solution above passed all 22 named cases using `python3 -m unittest -v` in an isolated temporary directory.
- The temporary directory was removed. The real practice method still contains only `pass`.
