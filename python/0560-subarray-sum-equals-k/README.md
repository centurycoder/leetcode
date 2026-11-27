# 560. Subarray Sum Equals K

[LeetCode 560: Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

**Difficulty:** Medium

Given an integer array `nums` and an integer `k`, return the total number of subarrays whose sum equals `k`. A subarray is a contiguous, non-empty sequence of elements. Count distinct index ranges, even when their values are identical.

**Constraints:**

- `1 <= len(nums) <= 20_000`
- `-1000 <= nums[i] <= 1000`
- `-10_000_000 <= k <= 10_000_000`

## Examples

| Input | Output |
| --- | ---: |
| `nums = [1, 1, 1], k = 2` | `2` |
| `nums = [1, 2, 3], k = 3` | `2` |

In the first example, both adjacent pairs sum to `2`. In the second, the matching subarrays are `[1, 2]` and `[3]`.

## Python API

```python
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pass
```

No structural types or fixtures are needed. Tests import `Solution` from the local `solution.py` and use a fresh instance and input list for each named case.

## Tests

From `python/0560-subarray-sum-equals-k/`, run:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

The tests cover both published examples; minimum-length matching and nonmatching inputs; zero and negative targets; duplicate values and repeated prefix sums; overlapping, interior, and whole-array ranges; contiguity; and the input-length, element-value, and target boundaries. For `20_000` zeros and target zero, all `n(n + 1) / 2 = 200_010_000` non-empty ranges count. For `20_000` copies of `1000` and target `10_000_000`, exactly the `10_001` ranges of length `10_000` count; the negative counterpart has the same count.

**The practice source intentionally contains only `pass`. Tests will fail with `None` instead of the expected counts until you implement `subarraySum`.**

---

## Standard solution

### Approach and correctness

Let `P[j]` be the sum of the first `j` elements, with `P[0] = 0`. The subarray from index `i` through `j - 1` has sum `P[j] - P[i]`. It equals `k` exactly when `P[i] = P[j] - k`.

Maintain the running prefix sum and a dictionary containing the frequency of each earlier prefix sum. Seed the dictionary with `{0: 1}` to count ranges starting at index zero. At each element, add the frequency of `prefix_sum - k` to the answer, then record the current prefix sum. Querying before recording ensures `i < j`, excluding empty subarrays when `k = 0`. Frequencies preserve every distinct starting index when prefix sums repeat.

Each matching range is counted once, at its ending index. The prefix-difference identity holds for positive, zero, and negative values, so cancellation does not invalidate the approach.

The following is a complete drop-in replacement for `solution.py`:

```python
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_counts = {0: 1}
        prefix_sum = 0
        total = 0

        for value in nums:
            prefix_sum += value
            total += prefix_counts.get(prefix_sum - k, 0)
            prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1

        return total
```

**Complexity:** `O(n)` expected time and `O(n)` auxiliary space for at most `n + 1` distinct prefix sums, where `n = len(nums)`. The output is a single integer (`O(1)` output space under these constraints). No sorting or recursion is used, and the input is not mutated.

Statement and signature cross-check: [LeetCode.ca's problem mirror](https://leetcode.ca/2017-06-12-560-Subarray-Sum-Equals-K/). The standard implementation above is not presented as an official editorial solution.
