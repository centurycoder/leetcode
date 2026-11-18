# 274. H-Index

**Difficulty:** Medium

Given `citations`, where each element is the citation count for one paper, return the largest `h` such that at least `h` papers have at least `h` citations each.

**LeetCode Go API:** `func hIndex(citations []int) int`

## Examples

- `citations = [3,0,6,1,5]` → `3`
- `citations = [1,3,1]` → `1`

## Constraints

- `1 <= citations.length <= 5000`
- `0 <= citations[i] <= 1000`

## Standard Bucket-Counting Implementation

Count papers in citation buckets from `0` through `n`, where `n` is the number of papers. Citation counts at least `n` share the `n` bucket because the h-index cannot exceed the number of papers. Accumulate bucket counts from high to low; the first `h` with at least `h` papers is the answer.

```go
func hIndex(citations []int) int {
	n := len(citations)
	counts := make([]int, n+1)
	for _, citationCount := range citations {
		if citationCount >= n {
			counts[n]++
		} else {
			counts[citationCount]++
		}
	}

	papersAtLeastH := 0
	for h := n; h >= 0; h-- {
		papersAtLeastH += counts[h]
		if papersAtLeastH >= h {
			return h
		}
	}
	return 0
}
```

This approach takes **O(n) time** and **O(n) extra space**.

## Sorted Implementation Analysis

`solution.go` sorts citations in descending order, then scans from the highest citation count. At index `i`, the candidate h-index is `i+1`. If that paper has fewer than `i+1` citations, no later paper can qualify: citations are non-increasing while the required count increases. The number of preceding qualifying papers, `i`, is the answer. If every paper qualifies, the answer is `n`.

The sort and reverse operate in place, so this implementation **mutates the input slice**. It takes **O(n log n) time** and does not allocate a separate citation slice. The direct early return avoids the original result calculation: after at least one successful iteration, the previous citation is guaranteed to be at least `i`, making the extra conditional unnecessary.
