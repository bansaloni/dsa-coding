class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False 
        
        m1, m2 = {}, {}
        for i, j in zip(s, t):
            m1[i] = m1[i]+1 if i in m1 else 1
            m2[j] = m2[j]+1 if j in m2 else 1
        return m1==m2