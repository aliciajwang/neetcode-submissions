class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            targ = -nums[i]
            a = i+1
            b = len(nums) - 1
            while a < b:
                if nums[a] + nums[b] == targ:
                    res.append([nums[i], nums[a], nums[b]])
                    a+=1
                    while a >= 0 and a < len(nums) and nums[a] == nums[a - 1]:
                        a+=1
                    b-=1
                elif nums[a] + nums[b] < targ:
                    a+=1

                else:
                    b-=1
        return res

         



# a + b + c = 0




        
