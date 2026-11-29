# 1004. Max Consecutive Ones III

**Difficulty:** Medium

**LeetCode:** https://leetcode.com/problems/max-consecutive-ones-iii/

## Problem

Given a binary array `nums` and an integer `k`, return the maximum number of consecutive ones obtainable by flipping at most `k` zeros to ones. The chosen elements must form a contiguous subarray; return its length, not its contents.

### Examples

1. `nums = [1,1,1,0,0,0,1,1,1,1,0]`, `k = 2` → `6`.
   Flip the zeros at indices 5 and 10 (zero-based). Indices 5 through 10 form a run of six ones.
2. `nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]`, `k = 3` → `10`.
   Flip the zeros at indices 4, 5, and 9. Indices 2 through 11 form a run of ten ones.

### Constraints

- `1 <= nums.length <= 100000`
- `nums[i]` is either `0` or `1`.
- `0 <= k <= nums.length`

### Python API and local harness

`Solution.longestOnes(self, nums: List[int], k: int) -> int`, with `List` imported from `typing`.

No structural types or fixtures are needed. Tests import `Solution` from the local `solution.py`; each named case gets a fresh solution instance and a copied input list. Only the returned length is specified; the tests do not require a mutated array or a particular choice of flipped indices.

## Local Tests

From `python/1004-max-consecutive-ones-iii/`, run:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

`solution.py` intentionally contains only `pass` in the practice method. Tests will fail because it returns `None` until you implement it; the tests are not skipped or marked as expected failures.

The 20 named subtests cover both published examples, single-element inputs, zero flips, all ones, all zeros, partial and full flip budgets, unused budget, alternating values, optimal prefix/suffix/interior intervals, preserving an earlier best, advancing past leading ones, and the maximum length and budget. Every expected result follows from the problem contract; the tests call the practice source, not the reference below.

Migration verification: all 20 subtests failed against the pass-only skeleton with `None` instead of the expected integer; there were no import or syntax errors. All 20 subtests passed against the README implementation in an isolated temporary copy. The temporary copy was removed, and the real practice method remains pass-only.

---

## Standard solution

**Spoilers below.** This complete implementation is a drop-in replacement for `solution.py`; it is not present in the practice source.

Maintain a sliding window with at most `k` zeros. Extend its right endpoint one element at a time, counting zeros. Whenever the window has too many zeros, advance its left endpoint until it is valid again. Record the largest valid window length.

### Why it works

A subarray can become all ones using at most `k` flips exactly when it contains at most `k` zeros. For each right endpoint, shrinking removes only invalid starting positions: extending an already invalid subarray cannot reduce its zero count. Once the window is valid, its left endpoint is the earliest still-feasible start, so it is the longest feasible window ending there. Taking the maximum over all right endpoints gives the answer. When `k = 0` and the current element is zero, shrinking may leave an empty window of length zero.

```python
from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = zeros = best = 0
        for right, num in enumerate(nums):
            if num == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            length = right - left + 1
            if length > best:
                best = length
        return best
```

### Complexity

- **Time:** `O(n)`, where `n = len(nums)`. Each endpoint advances at most `n` times; the inner shrinking loop is linear across the entire scan.
- **Auxiliary space:** `O(1)` under the documented bounds; no copies, sorting, or recursion.
- **Output space:** `O(1)` for the returned integer.
- This implementation does not mutate `nums`.

### Statement and signature sources

- [Canonical LeetCode problem](https://leetcode.com/problems/max-consecutive-ones-iii/) (difficulty available in search results; direct access returned HTTP 403 during generation).
- [Statement, examples, constraints, and Python signature mirror](https://leetcode.ca/2018-08-30-1004-Max-Consecutive-Ones-III/).
