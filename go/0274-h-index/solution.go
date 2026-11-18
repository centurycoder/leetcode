package solution

import "slices"

func hIndex(citations []int) int {
	slices.Sort(citations)
	slices.Reverse(citations)

	for i, citationCount := range citations {
		if citationCount < i+1 {
			return i
		}
	}
	return len(citations)
}
