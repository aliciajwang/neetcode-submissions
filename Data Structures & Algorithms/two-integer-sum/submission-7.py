class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      t = {}

      for x in range(len(nums)):
        diff = target - nums[x]
        if diff in t:
            return [t[diff], x]
        t[nums[x]] = x
      return []