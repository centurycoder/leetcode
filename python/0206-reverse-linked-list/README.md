# 206. Reverse Linked List

**Difficulty:** Easy  
**LeetCode:** https://leetcode.com/problems/reverse-linked-list/

## Problem

Given the head of a singly linked list, reverse the list and return the head of the reversed list. The list may be empty.

### Constraints

- The number of nodes is in `[0, 5000]`.
- `-5000 <= Node.val <= 5000`.

### Published examples

| Input | Output |
| --- | --- |
| `head = [1, 2, 3, 4, 5]` | `[5, 4, 3, 2, 1]` |
| `head = [1, 2]` | `[2, 1]` |
| `head = []` | `[]` |

The statement, examples, constraints, and Easy difficulty were checked against the [Doocs LeetCode mirror](https://github.com/doocs/leetcode/blob/main/solution/0200-0299/0206.Reverse%20Linked%20List/README_EN.md). The canonical problem page is linked above.

### Python API

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        pass
```

`ListNode` is supplied by LeetCode. This directory defines a local compatible node with integer `val` and optional `next` fields so the source and tests run independently. Reversal changes links between the input nodes; node values are not changed. The problem also asks whether both iterative and recursive approaches can be implemented; this API requires the single `reverseList` method.

## Run tests

From `python/0206-reverse-linked-list/`:

```sh
python3 -m unittest -v
```

Run test discovery from this problem directory to avoid cross-problem `solution` import collisions. The named cases cover all published examples, empty and one-node lists, duplicates, negative and boundary values, ordering, and the maximum node count. Each case constructs a fresh list and calls a fresh `Solution` instance; result traversal also detects cycles.

**The practice method in `solution.py` is intentionally empty (`pass`).** It returns `None`, so tests that expect a non-empty result will fail until you implement it. Tests are not skipped or marked as expected failures.

---

## Standard solution

**Spoilers below.** This implementation is a drop-in replacement for `solution.py`; the practice source contains no algorithm.

Walk the list once while maintaining `previous`, the head of the already reversed prefix, and `current`, the head of the remaining suffix. Save `current.next` before redirecting the link to `previous`, then advance both references. At completion, `previous` is the new head. The saved pointer prevents losing the unreversed suffix, and every original node is linked exactly once in reverse order.

```python
from __future__ import annotations

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional[ListNode] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        previous: Optional[ListNode] = None
        current = head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous
```

### Complexity

For `n` nodes, time is `O(n)`: each node is visited once. Auxiliary space is `O(1)`; the returned list reuses the input nodes, so no additional output structure is allocated. The input's links are mutated, but node values are unchanged. The solution is iterative and uses no recursion or sorting.
