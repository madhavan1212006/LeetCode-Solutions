class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d=Counter(s)
        
        for i in t:
            if i not in d or d[i]==1:
                return False
        return True
       