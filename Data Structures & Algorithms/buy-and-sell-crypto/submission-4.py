class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        profit = 0
        maxProfit = 0
        while r < len(prices):
            if prices[l] >= prices[r]:
                l = r
                r = l + 1
                if r >= len(prices):
                    break
                continue
            profit = prices[r] - prices[l]
            print(prices[l],prices[r], profit)
            r += 1
            if profit > maxProfit:
                maxProfit = profit
        return maxProfit