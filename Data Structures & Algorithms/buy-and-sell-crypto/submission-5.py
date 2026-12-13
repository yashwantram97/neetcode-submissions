class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        maxProfit = 0
        for i in range(len(prices) - 1):
            if prices[l] > prices[r]:
                l = r
            else:
                maxProfit = max(maxProfit, prices[r] - prices[l])  
            r += 1
        return maxProfit