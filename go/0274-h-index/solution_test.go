package solution

import "testing"

func TestHIndex(t *testing.T) {
	tests := []struct {
		name      string
		citations []int
		want      int
	}{
		{name: "example one", citations: []int{3, 0, 6, 1, 5}, want: 3},
		{name: "example two", citations: []int{1, 3, 1}, want: 1},
		{name: "all papers qualify", citations: []int{100, 100, 100}, want: 3},
		{name: "no papers qualify", citations: []int{0, 0, 0}, want: 0},
		{name: "h index below paper count", citations: []int{4, 4, 0, 0, 0}, want: 2},
		{name: "empty input", citations: []int{}, want: 0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := hIndex(tt.citations); got != tt.want {
				t.Errorf("hIndex(%v) = %d, want %d", tt.citations, got, tt.want)
			}
		})
	}
}
