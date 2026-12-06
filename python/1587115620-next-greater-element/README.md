# 1587115620. Next Greater Element

[GeeksforGeeks: Next Greater Element](https://www.geeksforgeeks.org/problems/next-larger-element-1587115620/1)

**Difficulty:** Medium

Given an integer array `arr`, return a list of the same length where each position contains the first strictly greater value to the right of that array element. If no such value exists, use `-1`.

**Constraints:** The accessible practice statement identifies `arr` as an integer array but does not expose numeric bounds. No unstated value or length limits are assumed in this skeleton.

## Examples

| Input | Output |
| --- | --- |
| `arr = [1, 3, 2, 4]` | `[3, 4, 4, -1]` |
| `arr = [6, 8, 0, 1, 3]` | `[8, -1, 1, 3, -1]` |
| Image example: `arr = [1, 4, 6, 3, 2, 7]` | `[4, 6, 7, 7, 7, -1]` |

The first two are published GeeksforGeeks examples. The last is the example shown in the supplied image.

## Python API

```python
from typing import List


class Solution:
    def nextLargerElement(self, arr: List[int]) -> List[int]:
        pass
```

This follows the GeeksforGeeks `Solution.nextLargerElement(arr)` method shape. The returned list is in input order; the input list is not mutated.

## Tests

From `python/1587115620-next-greater-element/`, run:

```sh
python3 -m unittest -v
```

Run discovery from this problem directory so `from solution import Solution` resolves to this problem's module rather than another problem's `solution.py`.

The tests cover the published examples and supplied image example, a single-element minimum-size case, increasing and decreasing order, duplicate values with strict comparison, nearest-greater selection, and input immutability.

**The practice source intentionally contains only `pass`. Tests will fail with `None` instead of the expected result lists until you implement `nextLargerElement`.**

---

## Standard solution

### Approach and correctness

Scan the array from left to right and keep indices whose next greater value has not yet been found on a stack. When the current value is greater than the value at the stack's top index, it is the first greater value to the right for that index: any earlier value between them would already have resolved and removed that index. Pop and record answers while this condition holds, then push the current index. Any indices left at the end have no greater value to their right and keep the initialized answer `-1`.

This comparison is strict (`<`), so an equal value never counts as greater. The input is only read, not modified.

The following is a complete drop-in replacement for `solution.py`:

```python
from typing import List


class Solution:
    def nextLargerElement(self, arr: List[int]) -> List[int]:
        result = [-1] * len(arr)
        unresolved = []

        for i, value in enumerate(arr):
            while unresolved and arr[unresolved[-1]] < value:
                result[unresolved.pop()] = value
            unresolved.append(i)

        return result
```

**Complexity:** `O(n)` time because each index is pushed and popped at most once. Auxiliary space is `O(n)` for the stack; the returned result uses `O(n)` output space. The input is not mutated. No sorting or recursion is used.

## Verification note

The practice implementation is deliberately empty, so the documented tests will fail until the method is implemented. The standard implementation is separated here for study and checked against the tests in an isolated copy.
