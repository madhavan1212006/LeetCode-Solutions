class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price=float('inf')
        max_profit=0
        for i in prices:
            if i <min_price:
                min_price=i
            profit=i-min_price
            max_profit=max(profit,max_profit)
        return max_profit

        