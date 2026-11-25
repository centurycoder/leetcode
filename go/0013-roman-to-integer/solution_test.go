package solution

import "testing"

func TestRomanToInt(t *testing.T) {
	tests := []struct {
		name string
		s    string
		want int
	}{
		{name: "example one", s: "III", want: 3},
		{name: "example two", s: "LVIII", want: 58},
		{name: "example three", s: "MCMXCIV", want: 1994},
		{name: "subtractive four", s: "IV", want: 4},
		{name: "subtractive nine", s: "IX", want: 9},
		{name: "all subtractive pairs", s: "CDXLIX", want: 449},
		{name: "largest value", s: "MMMCMXCIX", want: 3999},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := romanToInt(tt.s); got != tt.want {
				t.Errorf("romanToInt(%q) = %d, want %d", tt.s, got, tt.want)
			}
		})
	}
}
