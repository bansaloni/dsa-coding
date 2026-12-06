class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # first get the frequency of every number
        count_map = {}
        for n in nums:
            if n in count_map:
                count_map[n]+=1
            else:
                count_map[n]=1
        
       
        n = len(nums)
        #group the numbers with same frequency
        freq = [[] for i in range (n+1)]
        for key, value in  count_map.items():
            freq[value].append(key)
        result = []
        
        for i in range(n, 0, -1):
            result.extend(freq[i])
           
            if len(result)==k :
                return result      
      

            
