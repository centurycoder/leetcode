package solution

import "testing"

func TestMaxProfit(t *testing.T) {
	tests := []struct {
		name   string
		prices []int
		want   int
	}{
		{
			name:   "example one",
			prices: []int{7, 1, 5, 3, 6, 4},
			want:   5,
		},
		{
			name:   "example two",
			prices: []int{7, 6, 4, 3, 1},
			want:   0,
		},
		{
			name:   "single day",
			prices: []int{5},
			want:   0,
		},
		{
			name:   "two days with profit",
			prices: []int{1, 5},
			want:   4,
		},
		{
			name:   "two days with loss",
			prices: []int{5, 1},
			want:   0,
		},
		{
			name:   "equal prices",
			prices: []int{3, 3, 3, 3},
			want:   0,
		},
		{
			name:   "increasing prices",
			prices: []int{1, 2, 3, 4, 5},
			want:   4,
		},
		{
			name:   "lowest price after highest price",
			prices: []int{5, 10, 1, 4},
			want:   5,
		},
		{
			name:   "best transaction after earlier rise",
			prices: []int{2, 4, 1, 7},
			want:   6,
		},
		{
			name:   "only one transaction allowed",
			prices: []int{1, 5, 2, 8},
			want:   7,
		},
		{
			name:   "zero purchase price",
			prices: []int{3, 0, 0, 5},
			want:   5,
		},
		{
			name:   "maximum price difference",
			prices: []int{0, 10000},
			want:   10000,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := maxProfit(tt.prices); got != tt.want {
				t.Errorf("maxProfit(%v) = %d, want %d", tt.prices, got, tt.want)
			}
		})
	}
}
