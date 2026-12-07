class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lm = [1]*len(nums)
        rm = [1]*len(nums)

        for i in range (1, len(nums)):
            lm[i]= nums[i-1]*lm[i-1]
        
        rm = 1
        for i in range(len(nums)-2, -1, -1):
            rm = nums[i+1]*rm
            lm[i]*=rm

        return lm