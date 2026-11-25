package solution

import "testing"

func TestIntToRoman(t *testing.T) {
	tests := []struct {
		name string
		num  int
		want string
	}{
		{name: "example one", num: 3749, want: "MMMDCCXLIX"},
		{name: "example two", num: 58, want: "LVIII"},
		{name: "example three", num: 1994, want: "MCMXCIV"},
		{name: "one", num: 1, want: "I"},
		{name: "subtractive four", num: 4, want: "IV"},
		{name: "subtractive nine", num: 9, want: "IX"},
		{name: "decimal place boundary", num: 49, want: "XLIX"},
		{name: "all subtractive forms", num: 944, want: "CMXLIV"},
		{name: "largest value", num: 3999, want: "MMMCMXCIX"},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := intToRoman(tt.num); got != tt.want {
				t.Errorf("intToRoman(%d) = %q, want %q", tt.num, got, tt.want)
			}
		})
	}
}
