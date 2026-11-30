# 209. Minimum Size Subarray Sum

**Difficulty:** Medium  
**LeetCode:** https://leetcode.com/problems/minimum-size-subarray-sum/

## Problem

Given an array of positive integers `nums` and a positive integer `target`, return the minimum length of a contiguous subarray whose sum is **greater than or equal to** `target`. Return `0` if no such subarray exists.

A subarray consists of consecutive elements in the original order; choosing separated elements or sorting the array changes the problem. Return a length, not the elements or their indices.

### Constraints

- `1 <= target <= 1000000000`.
- `1 <= len(nums) <= 100000`.
- `1 <= nums[i] <= 10000`.

### Examples

| Input | Output |
| --- | --- |
| `target = 7, nums = [2, 3, 1, 2, 4, 3]` | `2` |
| `target = 4, nums = [1, 4, 4]` | `1` |
| `target = 11, nums = [1, 1, 1, 1, 1, 1, 1, 1]` | `0` |

In the first example, `[4, 3]` is a shortest qualifying subarray. In the second, either `[4]` suffices. In the third, even the entire array sums to less than the target.

**Follow-up:** After finding an O(n) solution, try an O(n log n) solution.

### Python API

`class Solution` exposes `def minSubArrayLen(self, target: int, nums: list[int]) -> int`.

Inputs are ordinary Python integers and a zero-indexed list. No local structural types or additional fixtures are needed. The tests assert the returned length; the statement does not impose an input-mutation requirement.

The statement, difficulty, examples, constraints, and Python API were verified using the [LeetCode Wiki mirror](https://leetcode.doocs.org/en/lc/209/); direct access to the canonical page returned HTTP 403.

## Run tests

From `python/0209-minimum-size-subarray-sum/`:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory, not the repository root, to avoid cross-problem `solution` import collisions.

`solution.py` now contains your sliding-window implementation. The tests exercise its returned results; no cases are skipped or marked as expected failures.

The 21 named cases cover all published examples, minimum target and array size, single values below/equal to/above the target, inclusive sum thresholds, insufficient totals, duplicates, optimal windows at different positions, repeated shrinking, contiguity, later improvements, tied minima, maximum array length, maximum element value, and maximum target. Zero or negative inputs are outside the constraints. Each case uses a fresh input list and `Solution` instance.

---

## Standard solution

**Spoilers below.** This complete standard implementation is a drop-in replacement for `solution.py`.

Maintain a sliding window and its sum. Add each new rightmost value. While the sum is at least `target`, record the window length and remove its leftmost value to try a shorter window. If no qualifying window was recorded, return `0`.

All values are positive, so removing values from the left strictly decreases the sum. For each right endpoint, shrinking visits the shortest qualifying window before the sum falls below the target. Any previously removed left endpoint already produced a qualifying window ending earlier; extending it cannot improve that recorded length. Therefore advancing the left endpoint never discards a potentially better answer, and the smallest recorded length is the global minimum.

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        best = n + 1
        left = 0
        window_sum = 0

        for right, value in enumerate(nums):
            window_sum += value
            while window_sum >= target:
                best = min(best, right - left + 1)
                window_sum -= nums[left]
                left += 1

        return 0 if best == n + 1 else best
```

## Implementation review and takeaways

Your implementation uses the same sliding-window approach. Putting left-pointer movement in an inner `while` separates two operations: **expand once, then shrink repeatedly**.

### Where to add `nums[right]`

Define what the running sum includes before deciding where to update it. In your explicit two-pointer implementation:

| Point in the outer loop | Meaning of `cur_sum` |
| --- | --- |
| Before adding `nums[right]` | Sum of `nums[left:right]`; `right` is not included yet |
| After adding, and during shrinking | Sum of `nums[left:right + 1]`; both endpoints are included |
| After incrementing `right` | Sum of `nums[left:right]` again |

Add `nums[right]` exactly once per outer iteration, before checking the threshold. Shrinking changes only `left`, so it must not add the rightmost value again.

While the sum qualifies, record the current length **before** subtracting `nums[left]` and advancing `left`. Use `while`, not `if`: removing one element may leave another qualifying, shorter window. Once the sum is below `target`, further shrinking cannot help because all values are positive; expand instead.

### Python `while ... else`

A loop's `else` executes when the loop finishes without `break`, including when its body never runs. The earlier inner loop had no `break`, so its `else` always executed. Your updated code places `right += 1` directly after the inner loop, with identical behavior and clearer intent.

### Time and space complexity

Let `n = len(nums)`. Your implementation takes **Θ(n) time**, despite the nested loops:

- `right` advances exactly `n` times.
- `left` never moves backward or resets, so it advances at most `n` times across the entire execution, not `n` times per outer iteration.
- Each element is added once and removed at most once; each step does constant work.

The two pointers therefore perform at most `2n` advances in total. Nested loops do not imply quadratic time when their total work is bounded this way.

Both implementations use **Θ(1) auxiliary space** and Θ(1) output space. Neither sorts, recurses, nor mutates the input.
