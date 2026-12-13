class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        a = 0
        b = len(heights) - 1

        while a < b:
            res = max(res, (min(heights[a], heights[b])) * (b - a))

            if heights[a] > heights[b]:
                b -= 1
            else:
                a += 1
        return res