class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        start = 0
        s = set()
        longest = 0
        for i in nums:
            s.add(i)

        for x in nums:
            if x - 1 not in s:
                length = 0
                while (x +length) in s:
                    length +=1
                longest = max(length, longest)
        
        return longest


            

        