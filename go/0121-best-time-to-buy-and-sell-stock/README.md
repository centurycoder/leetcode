# 121. Best Time to Buy and Sell Stock

**Difficulty:** Easy

Given an array `prices`, where `prices[i]` is the stock price on day `i`, choose one day to buy one stock and a later day to sell it.

Return the maximum profit from this single transaction, or `0` if no profit is possible. You must buy before you sell.

**LeetCode Go API:** `func maxProfit(prices []int) int`

## Examples

- `prices = [7,1,5,3,6,4]` → `5`: buy on day 2 at `1`, then sell on day 5 at `6`.
- `prices = [7,6,4,3,1]` → `0`: no profitable transaction is possible.

## Implementation Analysis

The current implementation is correct. It uses the same greedy idea as the standard solution, but tracks the best buying **index** instead of the lowest **price**.

### Why Moving the Buying Cursor Works

At the start of each iteration:

- `i` is the candidate buying day, and `prices[i]` is the minimum price among the days before `j`.
- `j` is the candidate selling day.
- `max` holds the best profit found so far.

If `prices[j] > prices[i]`, the implementation checks whether selling on day `j` improves the best profit.

Otherwise, `prices[j] <= prices[i]`, so moving `i` to `j` is safe: for any future selling day, buying at this new price gives at least as much profit as buying at the old price. Previously found profits remain stored in `max`.

The cursor moves for a **lower or equal** price, not just a strictly lower price. Both are safe. Setting `j = i + 1` keeps the selling day strictly after the buying day.

### Comparison with the Standard Implementation

For the problem's nonempty input:

```go
func maxProfit(prices []int) int {
	minPrice := prices[0]
	bestProfit := 0

	for _, price := range prices[1:] {
		if price < minPrice {
			minPrice = price
		}

		if profit := price - minPrice; profit > bestProfit {
			bestProfit = profit
		}
	}

	return bestProfit
}
```

Updating `minPrice` before calculating profit can compare a day with itself, but that produces only zero profit and cannot improve `bestProfit`.

Both implementations take **O(n) time and O(1) extra space**. In the current implementation, `j` advances exactly once per iteration; resetting `i` does not restart the scan.

### Readability

The current approach is understandable and does not need a rewrite. The standard version is slightly clearer because its state directly expresses the reasoning: "lowest price seen" and "best profit seen." The cursor version additionally requires the reader to follow two indices and their updates.

Small readability improvements, without changing the approach:

- Rename `i` to `buy`, `j` to `sell`, and `max` to `bestProfit`.
- Put the selling cursor's increment in the loop header: `for sell := 1; sell < len(prices); sell++`.
- With that loop header, keep only `buy = sell` in the reset branch; the explicit cursor increments become unnecessary.
- Remove `continue`; it is already the last statement of the loop body.

### Review Verification

All 12 existing test cases passed during review. The current implementation and the standard version also matched a brute-force buy/sell search for all **97,655 arrays** with lengths 1–7 and prices 0–4.

## Local Tests

```sh
go test ./go/0121-best-time-to-buy-and-sell-stock
```

Tests cover both examples, single-day and two-day inputs, equal and increasing prices, buy-before-sell ordering, choosing the best single transaction, and zero-price purchases.
