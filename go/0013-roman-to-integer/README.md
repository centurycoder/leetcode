# 13. Roman to Integer

**Difficulty:** Easy

Roman numerals use seven symbols: `I` = 1, `V` = 5, `X` = 10, `L` = 50, `C` = 100, `D` = 500, and `M` = 1000. Usually, symbols are written from largest to smallest and their values are added. When a smaller symbol precedes a larger one, subtract the smaller value instead. The valid subtractive pairs are `IV`, `IX`, `XL`, `XC`, `CD`, and `CM`.

Given a valid Roman numeral `s`, convert it to an integer.

**LeetCode Go API:** `func romanToInt(s string) int`

## Examples

- `s = "III"` → `3`
- `s = "LVIII"` → `58`
- `s = "MCMXCIV"` → `1994`

## Constraints

- `1 <= s.length <= 15`
- `s` contains only `I`, `V`, `X`, `L`, `C`, `D`, and `M`.
- `s` is a valid Roman numeral in the range `[1, 3999]`.

## Standard Implementation

Scan from left to right. If a symbol's value is smaller than the next symbol's value, subtract it; otherwise, add it. The valid-input guarantee means this comparison covers all six subtractive pairs. A switch maps each symbol to its value without a per-call lookup map.

```go
func romanToInt(s string) int {
	total := 0
	for i := 0; i < len(s); i++ {
		value := romanValue(s[i])
		if i+1 < len(s) {
			nextValue := romanValue(s[i+1])
			if value < nextValue {
				total += nextValue - value
				i++
				continue
			}
		}
		total += value
	}
	return total
}

func romanValue(symbol byte) int {
	switch symbol {
	case 'I':
		return 1
	case 'V':
		return 5
	case 'X':
		return 10
	case 'L':
		return 50
	case 'C':
		return 100
	case 'D':
		return 500
	case 'M':
		return 1000
	default:
		return 0
	}
}
```

This takes **O(n) time** and **O(1) extra space**.

## Local Tests

```sh
go test ./go/0013-roman-to-integer
```

