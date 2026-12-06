# 215. Kth Largest Element in an Array

**Difficulty:** Medium  
**LeetCode:** https://leetcode.com/problems/kth-largest-element-in-an-array/

## Problem

Given an integer array `nums` and an integer `k`, return the `k`th largest element in the array. “Largest” refers to sorted order, so duplicate values count separately; the answer is not the `k`th distinct value.

### Constraints

- `1 <= k <= len(nums) <= 100000`
- `-10000 <= nums[i] <= 10000`

### Examples

| Input | Output |
| --- | --- |
| `nums = [3, 2, 1, 5, 6, 4], k = 2` | `5` |
| `nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4` | `4` |

### Python API

`class Solution` exposes `def findKthLargest(self, nums: list[int], k: int) -> int`.

The input is a regular Python list; no local structural types or fixtures are needed. The standard solution below leaves the input unchanged.

The canonical LeetCode page was inaccessible during generation (HTTP 403). The statement, examples, constraints, and title were checked against the [LeetCode.ca mirror](https://leetcode.ca/2016-07-02-215-Kth-Largest-Element-in-an-Array/); LeetCode's search result lists the difficulty as Medium.

## Run tests

From `python/0215-kth-largest-element-in-an-array/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory to avoid cross-problem `solution` import collisions.

**`solution.py` is intentionally unimplemented:** its method contains only `pass`, so it returns `None`. The tests will fail on result assertions until you implement it; they do not skip or expect failures. The 14 named cases cover both published examples, minimum input size, first and last rank, duplicate multiplicity, negative and boundary values, sorted input orders, and the maximum array length. Each case uses a fresh input list and `Solution` instance.

---

## Standard solution

**Spoilers below.** This implementation is a complete drop-in replacement for `solution.py`; the practice source contains no algorithm.

Maintain a min-heap containing the largest `k` values seen so far. Until it contains `k` values, add each input value. Thereafter, push each new value and remove the smallest heap value; this keeps the heap at size `k` and discards only values that cannot be among the largest `k`. Once all values are processed, the heap minimum is exactly the `k`th largest value.

The invariant is that after processing any prefix, the heap holds the largest `k` values in that prefix, or all values if the prefix is shorter than `k`. The smallest value among the final `k` values therefore has rank `k` in descending order. Heap entries are individual values, so duplicate values correctly count toward the rank.

```python
from heapq import heappop, heappush


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        min_heap = []
        for value in nums:
            heappush(min_heap, value)
            if len(min_heap) > k:
                heappop(min_heap)
        return min_heap[0]
```

**Complexity:** `O(n log k)` time and `O(k)` auxiliary space for a heap of at most `k` values, where `n = len(nums)`. The returned integer uses `O(1)` output space. The input is not mutated; the algorithm uses neither sorting nor recursion.
