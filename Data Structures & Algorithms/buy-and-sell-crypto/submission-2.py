class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_val = prices[0]
        ans = 0
        for price in prices: 
            if min_val > price: 
                min_val = price
            if price - min_val > ans:
                ans = price - min_val
        return ans