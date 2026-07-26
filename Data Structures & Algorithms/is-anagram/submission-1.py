class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False 
        
        m = {}
        for i, j in zip(s, t):
            m[i] = m[i]+1 if i in m else 1
            m[j] = m[j]-1 if j in m else -1
            
        for i in m.values():
            if i!=0:
                return False
        return True 