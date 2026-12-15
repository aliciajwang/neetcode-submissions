class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        res = []
        intervals.sort()
        print(intervals)
        floor = -1
        ceil = -1
        curr = -1
        for x,y in intervals:
            if x > floor and x > ceil:
                res.append([x,y])
                floor = x
                ceil = y
                curr+=1
            elif x <= ceil:
                if y > ceil:
                    res[curr] = [floor, y] 
                    ceil = y

        return res







