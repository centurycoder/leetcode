# 2461. Maximum Sum of Distinct Subarrays With Length K

[LeetCode 2461: Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/)

**Difficulty:** Medium

Given an integer array `nums` and an integer `k`, return the maximum sum among all contiguous subarrays of length exactly `k` whose elements are all distinct. If no such subarray exists, return `0`. Distinctness applies within each candidate subarray, not across the entire input. Return the sum, not the subarray or its indices.

**Constraints:**

- `1 <= k <= len(nums) <= 100_000`
- `1 <= nums[i] <= 100_000`

## Examples

| Input | Output |
| --- | ---: |
| `nums = [1, 5, 4, 2, 9, 9, 9], k = 3` | `15` |
| `nums = [4, 4, 4], k = 3` | `0` |

In the first example, the eligible windows are `[1, 5, 4]`, `[5, 4, 2]`, and `[4, 2, 9]`, with sums `10`, `11`, and `15`. The remaining windows repeat `9` and are ineligible. In the second example, the only window repeats `4`, so no valid window exists.

## Python API

`Solution.maximumSubarraySum(self, nums: List[int], k: int) -> int`, with `List` imported from `typing`.

No structural types or fixtures are needed. Tests import `Solution` from the local `solution.py`; each named case receives a fresh solution instance and input list. Tied maximizing windows need no tie-breaking rule because only their sum is returned. Tests do not impose behavior for empty input, invalid `k`, zero or negative elements, or input mutation: none is required by the problem contract.

## Tests

From `python/2461-maximum-sum-of-distinct-subarrays-with-length-k/`, run:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

The 24 named cases cover both published examples; minimum size and element bounds; `k = 1` and `k = n`; maxima at the beginning, interior, and end; larger but ineligible sums; adjacent and nonadjacent duplicates; repeated values leaving a window; identical entering and leaving values; invalid windows between valid ones; contiguity and exact length; tied windows; and maximum input length. Results are compared with exact expected sums.

For the distinct array `1` through `100_000` with `k = n`, the only window sums to `100_000 * 100_001 / 2 = 5_000_050_000`, exceeding signed 32-bit range. For `100_000` copies of `100_000` with `k = 2`, every window has a duplicate and the answer is `0`. For `99_998` ones followed by `99_999` and `100_000` with `k = 3`, only the final window is distinct, and its sum is `200_000`.

**The practice source intentionally contains only `pass`. Tests will fail because it returns `None` until you implement `maximumSubarraySum`.**

---

## Standard solution

### Approach and correctness

Maintain a fixed-length sliding window with a running sum and a dictionary mapping each present value to its frequency. Add each incoming element. Once the window would exceed length `k`, subtract the outgoing element and decrement its frequency, deleting its key when the count becomes zero. After the first `k` elements, consider the sum only if the dictionary has exactly `k` keys.

After each update, the sum and frequencies describe exactly the last `k` elements, or the shorter initial prefix before a full window exists. For a full window containing `k` elements, having `k` distinct keys is equivalent to every frequency being one. Therefore only eligible windows update the answer. Every length-`k` contiguous window is examined once, so retaining the largest eligible sum gives the required maximum. Starting the answer at zero gives the specified result if no eligible window exists; all valid sums are positive under the constraints.

The following is a complete drop-in replacement for `solution.py`:

```python
from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        counts = {}
        window_sum = 0
        best_sum = 0

        for i, value in enumerate(nums):
            counts[value] = counts.get(value, 0) + 1
            window_sum += value

            if i >= k:
                outgoing = nums[i - k]
                window_sum -= outgoing
                counts[outgoing] -= 1
                if counts[outgoing] == 0:
                    del counts[outgoing]

            if i >= k - 1 and len(counts) == k:
                best_sum = max(best_sum, window_sum)

        return best_sum
```

**Complexity:** Expected `O(n)` time, where `n = len(nums)`, using expected constant-time dictionary operations. Auxiliary space is `O(k)` because the dictionary holds at most `k + 1` values during an update and zero-count entries are removed. The scalar result uses `O(1)` output space. No slices, sorting, or recursion are used, and this implementation does not mutate the input. Python integers represent sums beyond signed 32-bit range exactly.

Statement, examples, constraints, and difficulty cross-check: [Doocs problem mirror](https://github.com/doocs/leetcode/blob/main/solution/2400-2499/2461.Maximum%20Sum%20of%20Distinct%20Subarrays%20With%20Length%20K/README_EN.md). Python signature cross-check: [LeetCode The Hard Way](https://leetcodethehardway.com/solutions/2400-2499/maximum-sum-of-distinct-subarrays-with-length-k-medium/). The canonical LeetCode page returned HTTP 403 during generation. This standard implementation is not presented as an official editorial solution.
