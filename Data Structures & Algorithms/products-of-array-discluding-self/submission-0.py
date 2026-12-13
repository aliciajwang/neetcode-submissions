class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        prefixProduct = 1
        for i in range(len(nums)):
            prefix[i] = prefixProduct
            prefixProduct = prefixProduct * nums[i]

        suffixProduct = 1
        for j in range(len(nums) - 1, -1, -1):
            suffix[j] = suffixProduct
            suffixProduct = suffixProduct * nums[j]

        for k in range(len(nums)):
            nums[k] = prefix[k] * suffix[k]
        return nums


