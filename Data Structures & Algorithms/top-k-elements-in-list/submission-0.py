class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for i in nums:
            counter[i] = counter[i]+1 if i in counter else 1 
        
        return [key for key, value in Counter(counter).most_common(k)]