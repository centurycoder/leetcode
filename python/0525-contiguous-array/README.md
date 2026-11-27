# 525. Contiguous Array

[LeetCode 525: Contiguous Array](https://leetcode.com/problems/contiguous-array/)

**Difficulty:** Medium

Given a binary array `nums`, return the maximum length of a contiguous subarray containing an equal number of `0`s and `1`s.

**Constraints:** `1 <= len(nums) <= 100000`; each `nums[i]` is either `0` or `1`.

## Examples

| Input | Output |
| --- | ---: |
| `[0, 1]` | `2` |
| `[0, 1, 0]` | `2` |
| `[0, 1, 1, 1, 1, 1, 0, 0, 0]` | `6` |

## Python API

```python
class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        ...
```

## Standard solution: prefix balance and first occurrences

### Why this is a prefix-sum problem

Treat each `1` as `+1` and each `0` as `-1`. Let `P[i]` be the sum of these mapped values through index `i`, with `P[-1] = 0`. The mapped sum of a subarray from `l` through `r` is `P[r] - P[l - 1]`. Equal counts mean this difference is zero, so the two prefix sums must match: `P[r] = P[l - 1]`.

The prefix-sum pattern comes from this difference-of-prefixes relationship, not from requiring a prefix-sum array. Problem 303 stores `index → prefix sum` to answer arbitrary range queries. This problem instead stores `prefix sum → earliest index` to find the longest zero-sum range. The running balance is the current prefix sum; the dictionary retains the useful history of earlier prefix sums without storing every prefix separately.

### Approach

Store the earliest index of every balance; when the balance repeats, the distance from its first occurrence is a candidate answer. Seed balance zero at index `-1` to include subarrays beginning at index zero. Keeping only the earliest index maximizes the candidate length; later occurrences of the same balance would only produce shorter candidates at future positions.

```python
class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first_index = {0: -1}
        balance = 0
        longest = 0

        for index, value in enumerate(nums):
            balance += 1 if value == 1 else -1
            if balance in first_index:
                longest = max(longest, index - first_index[balance])
            else:
                first_index[balance] = index

        return longest
```

**Complexity:** `O(n)` expected time and `O(n)` auxiliary space for the prefix-balance map, where `n = len(nums)`. The input is not mutated.

## Tests

From this problem directory, run:

```sh
python3 -m unittest -v
```

The tests cover all published examples, minimum-length inputs, arrays with no balanced subarray, balanced prefixes and interiors, repeated balanced sections, and the maximum input length. Run discovery from this directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

`solution.py` intentionally contains only an empty method body. Tests are expected to fail until you implement `findMaxLength`.
