package solution

func intToRoman(num int) string {
	roman := []string{"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"}
	value := []int{1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1}

	output := ""
	for num > 0 {
		q := num / value[0]
		r := num % value[0]
		for q > 0 {
			output += roman[0]
			q--
		}
		num = r
		roman = roman[1:]
		value = value[1:]
	}
	return output
}
