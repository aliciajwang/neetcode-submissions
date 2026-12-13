class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        currMin = 100
        profit = 0

        for x in prices:
            if x < currMin:
                currMin = x
            
            profit = max(profit, x - currMin)
        
        return profit

        