class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_map = {}
        for i in range(len(strs)):
            t = "".join(sorted(strs[i]))
    
            if t in str_map:
                str_map[t].append(strs[i])
            else:
                str_map[t] =  [strs[i]]
        
        return list(str_map.values())


