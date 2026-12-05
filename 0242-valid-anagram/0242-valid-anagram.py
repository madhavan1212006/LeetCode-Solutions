class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) !=len(t):
            return False
        d=Counter(s)
        f=Counter(t)
        
        for i in t:
            if d[i]!=f[i]:
                return False
        return True
       