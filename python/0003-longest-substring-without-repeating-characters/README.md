# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium  
**LeetCode:** https://leetcode.com/problems/longest-substring-without-repeating-characters/

## Problem

Given a string `s`, return the length of its longest contiguous substring containing no repeated characters. A substring must be contiguous; a subsequence is not sufficient. Uppercase and lowercase letters are distinct, and spaces count as characters.

### Constraints

- `0 <= len(s) <= 50_000`.
- `s` consists of English letters, digits, symbols, and spaces.

### Published examples

| Input | Output | Explanation |
| --- | --- | --- |
| `s = "abcabcbb"` | `3` | `"abc"` is a longest substring without repeats. |
| `s = "bbbbb"` | `1` | A single `"b"` is the longest valid substring. |
| `s = "pwwkew"` | `3` | `"wke"` is valid; `"pwke"` is a subsequence, not a substring. |

## Python API

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pass
```

The block above shows the original practice signature. `solution.py` now contains a set-based sliding-window implementation. No structural types, imports, or fixtures are required. Return an integer length, not the substring itself. The input string is immutable.

## Run tests

From `python/0003-longest-substring-without-repeating-characters/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` imports this problem's practice source rather than another problem's `solution.py`.

The original practice method contained only `pass`, so its tests failed with `None` instead of the expected integer. The current implementation passes all 19 named cases.

The 19 named cases cover all three published examples, empty and single-character strings, all-distinct characters, adjacent and nonadjacent repeats, overlapping candidates, longest substrings at either end, case sensitivity, spaces, mixed letters/digits/symbols, and the 50,000-character upper boundary. Each case uses a fresh `Solution` instance.

---

## Standard solution

**Spoilers below.** This complete implementation is a drop-in replacement for `solution.py`; it is not included in the practice source.

### Approach and correctness

Use a sliding window and a dictionary mapping each character to its most recent index. Track the window's left boundary and the largest length seen. When processing a character at index `right`, move `left` past its previous occurrence only if that occurrence is still inside the window. Equivalently, take the maximum of the current boundary and one past the previous index; the boundary must never move backward.

Before adding each character, the window has no duplicates. Any new duplicate can only involve the character being added, so moving past its previous occurrence restores uniqueness while retaining the longest valid substring ending at `right`. Recording the largest such length over all ending positions gives the global optimum. For an empty string, the loop does not run and the result is zero.

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}
        left = 0
        longest = 0

        for right, char in enumerate(s):
            left = max(left, last_seen.get(char, -1) + 1)
            last_seen[char] = right
            longest = max(longest, right - left + 1)

        return longest
```

### Complexity

Let `n = len(s)` and let `Sigma` be the number of possible distinct input characters.

- **Time:** Expected `O(n)` with constant-time dictionary operations; each character is processed once.
- **Auxiliary space:** `O(min(n, Sigma))` for the last-seen dictionary. For a fixed character alphabet, this is bounded independently of `n`.
- **Output space:** `O(1)` for the returned integer. No substring is copied, no sorting or recursion is used, and the input is not mutated.

### Comparison with `solution.py`

The current set-based implementation is correct and has the same asymptotic complexity as the dictionary-based standard solution above. Neither implementation mutates the input.

| Aspect | Current implementation: sliding window + set | Standard implementation: last-seen dictionary |
| --- | --- | --- |
| Stored information | Characters currently in the window | Latest index of every character seen |
| Duplicate handling | Remove characters from the left until the duplicate is gone | Jump `left` directly past the previous occurrence |
| Expected time | `O(n)` | `O(n)` |
| Auxiliary space | `O(min(n, Sigma))` | `O(min(n, Sigma))` |

#### Why the current implementation works

At the beginning of each loop iteration, `char_set` contains exactly the distinct characters in `s[left:right]`, and `cur_len == right - left`. Here, `right` is the next character to process, not an included endpoint.

If `s[right]` is absent from the set, adding it preserves uniqueness; the implementation updates the best length and advances `right`. Otherwise, it removes `s[left]` and advances `left`, leaving `right` unchanged. Repeating this removal eventually removes the previous occurrence of `s[right]`, allowing the new character to enter the window. This retains the longest valid substring ending at each processed position, so the maximum is correct.

The `while` loop is not quadratic: each character enters the set once and leaves at most once. Both pointers move only forward, giving expected linear total work with constant-time set operations.

For `"abba"`, when processing the second `"b"`, the current implementation removes `"a"`, then the first `"b"`, before adding the second `"b"`. The standard implementation jumps `left` from `0` to `2`. Both preserve the same valid window. The dictionary avoids individual removals but retains entries for characters outside the current window; neither approach is universally faster without benchmarking. The set-based approach is also a conventional standard solution.

#### Optional simplification

`cur_len` duplicates information already available from the pointers. Removing it and its increment/decrement operations reduces the state that must stay synchronized. In the successful-add branch, calculate the candidate length **before incrementing `right`**:

```python
max_len = max(max_len, right - left + 1)
```

This is a maintainability suggestion, not a correctness fix. The implementation was left unchanged during review.

#### Observed verification

- The current implementation passed all 19 existing named cases using `python3 -m unittest -v`.
- Both implementations matched an independent brute-force check that enumerated all contiguous substrings for 3,280 input strings over the alphabet `"ab "`, covering lengths 0 through 7. The expected answers came from the substring contract, not either implementation.

### Statement and API sources

The canonical LeetCode listing identifies problem 3 and its Medium difficulty. The [statement and Python-signature mirror](https://leetcode.ca/2015-12-03-3-Longest-Substring-Without-Repeating-Characters/) supplies the examples, constraints, and `Solution.lengthOfLongestSubstring(self, s: str) -> int` signature when the canonical page blocks direct retrieval.
