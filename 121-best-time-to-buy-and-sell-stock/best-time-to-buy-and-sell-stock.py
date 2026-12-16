class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_profit = 0
        for i in range(len(prices)):
            if min_price > prices[i]:
                min_price = prices[i]
            if max_profit < prices[i] - min_price:
                max_profit = prices[i] - min_price
        return max_profit