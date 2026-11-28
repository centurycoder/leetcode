# 15. 3Sum

**Difficulty:** Medium

Given an integer array `nums`, return all unique triplets of values whose sum is zero. Each triplet must use three distinct indices. The order of the triplets and the order of values within each triplet do not matter.

**Constraints:** `3 <= len(nums) <= 3000`, `-100000 <= nums[i] <= 100000`.

## Examples

| Input | Output |
| --- | --- |
| `[-1, 0, 1, 2, -1, -4]` | `[[-1, -1, 2], [-1, 0, 1]]` |
| `[0, 1, 1]` | `[]` |
| `[0, 0, 0]` | `[[0, 0, 0]]` |

## Standard solution: sorting and two pointers

Sort the array and fix one value at a time. Search the remaining suffix with left and right pointers. If the sum is negative, increase the left pointer; if positive, decrease the right pointer. On a match, record the triplet, move both pointers, and skip repeated values. Skip repeated fixed values too, so no duplicate triplets are emitted. The indices are always distinct because `i < left < right`.

Once the fixed value is positive, all remaining values are positive too, so stop.

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result
```

**Complexity:** O(n²) time and O(n) auxiliary space for Python's sorting, excluding the output. The two-pointer scan itself uses O(1) auxiliary space. This implementation sorts `nums` in place.

## Run tests

From this directory:

```sh
python3 -m unittest -v
```

`solution.py` intentionally leaves `threeSum` empty for practice. Tests will fail until you implement it. Cases cover the examples, duplicate triplets, distinct-index requirements, repeated values, multiple matches, and input boundaries. Comparisons ignore output order without hiding duplicate triplets.
