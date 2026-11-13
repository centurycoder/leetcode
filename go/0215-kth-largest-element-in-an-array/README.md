# 215. Kth Largest Element in an Array

**Difficulty:** Medium

Given an integer array `nums` and an integer `k`, return the kth largest element in the array. This is the kth largest element in sorted order, not the kth distinct element.

Can you solve it without sorting?

**LeetCode Go API:** `func findKthLargest(nums []int, k int) int`

## Examples

- `nums = [3,2,1,5,6,4], k = 2` → `5`
- `nums = [3,2,3,1,2,4,5,5,6], k = 4` → `4`

## Constraints

- `1 <= k <= nums.length <= 100000`
- `-10000 <= nums[i] <= 10000`

## Heap Approach

Maintain a min-heap containing the largest `k` elements seen so far. Heapify `nums[:k]` in place, then replace the root whenever a larger element appears. The final root is the kth largest element; duplicates count separately.

### Heapify (`filterDown`)

`filterDown` is the operation commonly called **MIN-HEAPIFY** in textbooks, also known as sift-down. It assumes both child subtrees are already min-heaps; only the current node may violate heap order. Swap with the smaller child when necessary, then continue downward.

- **`ReplaceTop`:** changing only the root leaves both child subtrees as heaps, so heapify restores the whole heap.
- **`build`:** process internal nodes from the last non-leaf back to the root. Leaves are already heaps; each node's child subtrees have therefore been heapified before that node is processed. Bottom-up construction takes `O(k)` time, not `O(k log k)`.

### Code Suggestions (Not Yet Applied)

- For this problem, prefer a private, fixed-size helper with `min` and unconditional `replaceMin` operations. `Add` and `filterUp` are unnecessary on the selection path. Keep the top-k comparison in the caller.
- Document that the heap borrows and mutates its input storage; callers must not mutate those elements while the heap is in use. If retaining `Add`, limit the stored slice's capacity:

  ```go
  storage: input[:len(input):len(input)],
  ```

  This shares the existing elements without copying, but forces growth to allocate a new array rather than overwrite caller data beyond the original slice's length.
- Document that `Top` and `ReplaceTop` require a nonempty heap. For a reusable heap, expose `Len()` and define empty-operation behavior explicitly.
- Make `filterDown` iterative to reduce auxiliary stack space from `O(log k)` to `O(1)`; retain the same smaller-child selection and swap logic.

## Local Tests

```sh
go test ./go/0215-kth-largest-element-in-an-array
```

Tests cover both examples, duplicate ranks, single and equal elements, rank boundaries, negative values, zero, ordered inputs, and value boundaries.
