class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        the_map = {}
        if not nums :
            return []

        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in the_map:
                pointer2 = the_map[difference]
                return [pointer2, i]
            the_map[nums[i]] = i
        return [] 
            

        