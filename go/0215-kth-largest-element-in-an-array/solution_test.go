package solution

import "testing"

func TestFindKthLargest(t *testing.T) {
	tests := []struct {
		name string
		nums []int
		k    int
		want int
	}{
		{
			name: "example one",
			nums: []int{3, 2, 1, 5, 6, 4},
			k:    2,
			want: 5,
		},
		{
			name: "example two counts duplicates",
			nums: []int{3, 2, 3, 1, 2, 4, 5, 5, 6},
			k:    4,
			want: 4,
		},
		{
			name: "single element",
			nums: []int{7},
			k:    1,
			want: 7,
		},
		{
			name: "largest element",
			nums: []int{2, 9, 4, 1},
			k:    1,
			want: 9,
		},
		{
			name: "smallest element",
			nums: []int{2, 9, 4, 1},
			k:    4,
			want: 1,
		},
		{
			name: "all equal",
			nums: []int{5, 5, 5, 5},
			k:    3,
			want: 5,
		},
		{
			name: "negative elements",
			nums: []int{-3, -1, -2, -4},
			k:    2,
			want: -2,
		},
		{
			name: "zero among positive and negative elements",
			nums: []int{-1, 0, 1, 0, -2},
			k:    3,
			want: 0,
		},
		{
			name: "ascending input",
			nums: []int{1, 2, 3, 4, 5},
			k:    2,
			want: 4,
		},
		{
			name: "descending input",
			nums: []int{5, 4, 3, 2, 1},
			k:    4,
			want: 2,
		},
		{
			name: "value boundaries",
			nums: []int{-10000, 10000, 0, 10000, -10000},
			k:    2,
			want: 10000,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			nums := append([]int(nil), tt.nums...)
			if got := findKthLargest(nums, tt.k); got != tt.want {
				t.Fatalf("findKthLargest(%v, %d) = %d, want %d", tt.nums, tt.k, got, tt.want)
			}
		})
	}
}
