package solution

func romanToInt(s string) int {

	lookup := map[byte]int{
		'I': 1,
		'V': 5,
		'X': 10,
		'L': 50,
		'C': 100,
		'D': 500,
		'M': 1000,
	}

	total := 0
	for i := 0; i < len(s); {
		cur := 0
		if i+1 < len(s) {
			if s[i] == 'I' {
				if s[i+1] == 'V' {
					cur = 4
				}
				if s[i+1] == 'X' {
					cur = 9
				}
			}
			if s[i] == 'X' {
				if s[i+1] == 'L' {
					cur = 40
				}
				if s[i+1] == 'C' {
					cur = 90
				}
			}
			if s[i] == 'C' {
				if s[i+1] == 'D' {
					cur = 400
				}
				if s[i+1] == 'M' {
					cur = 900
				}
			}
		}
		// two digits
		if cur != 0 {
			total += cur
			i = i + 2
			continue
		}
		// one digits
		value, _ := lookup[s[i]]
		total += value
		i++
	}

	return total
}
