class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        the_map = {}
        if not nums :
            return []

        for i in range(len(nums)):
            if nums[i] in the_map:
                return [the_map[nums[i]], i]
            the_map[target - nums[i]] = i
        return [] 

        