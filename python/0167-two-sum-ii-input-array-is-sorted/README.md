# 167. Two Sum II - Input Array Is Sorted

**Difficulty:** Medium  
**LeetCode:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

## Problem

Given an integer array `numbers` sorted in non-decreasing order and an integer `target`, return the two **1-based indices** `[index1, index2]` whose values sum to `target`, with `1 <= index1 < index2 <= len(numbers)`.

There is exactly one solution. You may not use the same element twice. The solution must use only constant extra space.

### Constraints

- `2 <= len(numbers) <= 30000`.
- `-1000 <= numbers[i] <= 1000`.
- `numbers` is sorted in non-decreasing order.
- `-1000 <= target <= 1000`.
- Exactly one pair of distinct indices sums to `target`.

### Examples

| Input | Output |
| --- | --- |
| `numbers = [2, 7, 11, 15], target = 9` | `[1, 2]` |
| `numbers = [2, 3, 4], target = 6` | `[1, 3]` |
| `numbers = [-1, 0], target = -1` | `[1, 2]` |

### Python API

`class Solution` exposes `def twoSum(self, numbers: list[int], target: int) -> list[int]`.

Python input lists use zero-based indexing; returned indices must be one-based and increasing. No local structural types or fixtures are required.

Statement, examples, constraints, difficulty, and Python signature are also available in the [LeetCode Wiki mirror](https://leetcode.doocs.org/en/lc/167/).

## Run tests

From `python/0167-two-sum-ii-input-array-is-sorted/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory, not the repository root, to avoid cross-problem `solution` import collisions.

**`solution.py` is intentionally unimplemented:** `twoSum` contains only `pass`. Tests will fail because it returns `None` until you implement it; these are behavioral failures, not expected-failure or skipped tests.

The 15 named cases cover all published examples, minimum and maximum array lengths, equal values at distinct indices, zeros, irrelevant duplicates, forbidden index reuse, negative values, interior and endpoint pairs, and value/target boundaries. Each case uses a fresh input list and `Solution` instance. Exact output comparison checks the unique pair, increasing order, and one-based indexing. Tests do not impose an input-mutation requirement absent from the problem contract or mechanically measure the constant-space requirement.

---

## Standard solution

**Spoilers below.** This complete implementation is a drop-in replacement for `solution.py`; it is not present in the practice source.

Start two pointers at opposite ends of the sorted array. If their sum is too small, discard the left endpoint: pairing it with any smaller right value cannot reach the target. If the sum is too large, discard the right endpoint: pairing it with any larger left value cannot reach the target. Otherwise return the two indices plus one.

Each discarded endpoint cannot belong to a valid pair among the remaining elements, so the unique solution stays inside the search interval. The pointers remain distinct while searching. Since a solution is guaranteed, the search returns the pair before the pointers meet.

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
```

**Complexity:** O(n) time, since each iteration shrinks the interval. O(1) auxiliary space; the two-element output also uses O(1) space. No sorting, recursion, or input mutation is performed.
