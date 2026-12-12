class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        the_map = {}

        for x in range(len(nums)):
            difference = target - nums[x]
            if difference in the_map:
                return [the_map[difference], x]
            the_map[nums[x]] = x    

        return []    