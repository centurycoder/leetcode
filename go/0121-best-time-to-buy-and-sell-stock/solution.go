package solution

func maxProfit(prices []int) int {
	i := 0
	j := i + 1
	max := 0
	for j < len(prices) {
		if prices[j] > prices[i] {
			delta := prices[j] - prices[i]
			if delta > max {
				max = delta
			}
			j++
		} else {
			i = j
			j = i + 1
			continue
		}
	}
	return max
}
