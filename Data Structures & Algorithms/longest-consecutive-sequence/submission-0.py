class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        max_len = 0
        candidates = set()
        for i in nums:
            if i-1 not in nums:
                candidates.add(i)
        
        for i in candidates:
            length = 1
            while i+1 in nums:
                length+=1
                i+=1
            max_len = max(max_len, length)
        return max_len

            
            