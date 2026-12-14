class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        bar1 = 0
        bar2 = len(heights) - 1
        maximum = 0

        while bar1 != bar2:
            amount = min(heights[bar1], heights[bar2]) * (bar2 - bar1)

            if amount > maximum:
                maximum = amount

            if heights[bar1] <= heights[bar2]:
                bar1+=1
            else:
                bar2-=1

        return maximum