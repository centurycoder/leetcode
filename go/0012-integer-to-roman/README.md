# 12. Integer to Roman

**Difficulty:** Medium

Roman numerals use seven symbols: `I` = 1, `V` = 5, `X` = 10, `L` = 50, `C` = 100, `D` = 500, and `M` = 1000. The subtractive forms are `IV`, `IX`, `XL`, `XC`, `CD`, and `CM`.

Given an integer, convert it to a Roman numeral.

**LeetCode Go API:** `func intToRoman(num int) string`

## Examples

- `num = 3749` → `"MMMDCCXLIX"`
- `num = 58` → `"LVIII"`
- `num = 1994` → `"MCMXCIV"`

## Constraints

- `1 <= num <= 3999`

## Your Approach

Walk through the Roman values from largest to smallest. For each value, divide `num` to get how many times its symbol fits (`q`), append that symbol `q` times, and keep the remainder (`r`) for the next value. Including `900`, `400`, `90`, `40`, `9`, and `4` in the descending table naturally produces the required subtractive forms.

For `3749`, the first steps are `q = 3`, `r = 749` for `M`, then `q = 1`, `r = 249` for `D`. Continue with `C`, `XL`, and `IX` to get `MMMDCCXLIX`.

This is a sound greedy approach for the given range. A few changes make the code easier to follow:

- Keep each value beside its symbol instead of advancing two parallel slices; this makes it harder for the mappings to get out of sync.
- Iterate over the complete table rather than shortening both slices as the input is consumed.
- Replace the quotient/remainder bookkeeping and `q--` loop with `for num >= value`; append once and subtract once per symbol. The repeated subtraction states the greedy step directly.
- Use `strings.Builder` instead of `output += symbol`, which repeatedly creates and copies strings as the result grows.

## Suggested Solution

```go
package solution

import "strings"

func intToRoman(num int) string {
	conversions := [...]struct {
		value  int
		symbol string
	}{
		{1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"},
		{100, "C"}, {90, "XC"}, {50, "L"}, {40, "XL"},
		{10, "X"}, {9, "IX"}, {5, "V"}, {4, "IV"}, {1, "I"},
	}

	var result strings.Builder
	for _, conversion := range conversions {
		for num >= conversion.value {
			result.WriteString(conversion.symbol)
			num -= conversion.value
		}
	}
	return result.String()
}
```

The values are descending, so each conversion consumes the largest valid piece of the remaining number. The table includes the only permitted subtractive forms, which is why values such as `49` become `XLIX` rather than `IL`.

The running time is **O(k)** for a result of length `k`; auxiliary space is **O(1)** beyond the output buffer. Under the constraints, `k` is at most 15.

## Local Tests

```sh
go test ./go/0012-integer-to-roman
```
