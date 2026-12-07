class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_len = 0
        candidates = set()
        for i in num_set:
            if i-1 not in num_set:
                candidates.add(i)
        
        for i in candidates:
            length = 1
            while i+1 in num_set:
                length+=1
                i+=1
            max_len = max(max_len, length)
        return max_len

            
            