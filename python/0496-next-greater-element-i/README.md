# 496. Next Greater Element I

[LeetCode 496: Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)

**Difficulty:** Easy

Given distinct integer arrays `nums1` and `nums2`, where every value in `nums1` appears in `nums2`, find for each value in `nums1` the first strictly greater value to its right in `nums2`. Return `-1` when no greater value exists. The result order matches `nums1`.

**Constraints:**

- `1 <= len(nums1) <= len(nums2) <= 1000`
- `0 <= nums1[i], nums2[i] <= 10_000`
- All values in each array are unique, and every value in `nums1` occurs in `nums2`.

## Examples

| Input | Output |
| --- | --- |
| `nums1 = [4, 1, 2], nums2 = [1, 3, 4, 2]` | `[-1, 3, -1]` |
| `nums1 = [2, 4], nums2 = [1, 2, 3, 4]` | `[3, -1]` |

In the first example, `1` is followed first by `3`, while `4` and `2` have no greater values to their right. In the second, `2` is followed first by `3`, and `4` has no greater value.

## Python API

```python
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        pass
```

The method returns a new list in `nums1` order. Tests import `Solution` from the local `solution.py`, use fresh input lists per case, and check that neither input is mutated.

## Tests

From `python/0496-next-greater-element-i/`, run:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

The tests cover both published examples, minimum and maximum values, increasing and decreasing order, strict comparison, nearest-greater selection, resolving multiple waiting values, output order, and input immutability.

**The practice source intentionally contains only `pass`. Tests will fail with `None` instead of the expected result lists until you implement `nextGreaterElement`.**

---

## Standard solution

### Approach and correctness

Scan `nums2` from left to right with a stack of values whose next greater element has not yet been found. The stack is decreasing from bottom to top. When the current value is greater than the stack top, it is the first greater value to the right for that stack value: every position between that value and the current position was already scanned and was not greater. Pop and record this answer, repeating because one current value may resolve several earlier values. Then push the current value.

After scanning `nums2`, values still on the stack have no greater value to their right and therefore map to `-1`. Look up each `nums1` value in the map in its original order to produce the result.

The following is a complete drop-in replacement for `solution.py`:

```python
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}
        unresolved = []

        for value in nums2:
            while unresolved and unresolved[-1] < value:
                next_greater[unresolved.pop()] = value
            unresolved.append(value)

        return [next_greater.get(value, -1) for value in nums1]
```

**Complexity:** `O(len(nums1) + len(nums2))` expected time. Each `nums2` value is pushed and popped at most once; dictionary lookups are expected `O(1)`. Auxiliary space is `O(len(nums2))` for the stack and mapping. The returned list uses `O(len(nums1))` output space. The input lists are not mutated; no sorting or recursion is used.

## Verification note

The practice implementation is deliberately empty, so the documented tests will fail until the method is implemented. The README's standard implementation is provided separately for study and was checked against the tests in an isolated copy.
