class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        l = 0
        cheapest = prices[0]
        for r in range(len(prices)):
            if prices[r] < cheapest:
                cheapest = prices[r]
                l = r
            profit = max(profit, prices[r] - cheapest)

        return profit
        