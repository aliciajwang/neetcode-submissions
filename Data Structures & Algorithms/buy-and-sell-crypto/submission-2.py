class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        high = 0
        maxprofit = 0

        for price in prices:
            if price < low:
                low = price
                high = price
            else:
                high = max(high, price)

            if maxprofit < high - low:
                maxprofit = high - low

            
        return maxprofit




        