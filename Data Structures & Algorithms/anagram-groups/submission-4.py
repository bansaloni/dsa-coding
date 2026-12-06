class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}
        for s in strs:
            key = [0]*26
            for ch in s:
                
                index = ord(ch) - ord('a')
                
                key[index]+=1
              
            
            key = "#".join([str(x) for x in key])
          
            if key in hash_map:
                hash_map[key].append(s)
            else:
                hash_map[key] = [s]
          
        return (list(hash_map.values()))
        
                        


        
            
            




