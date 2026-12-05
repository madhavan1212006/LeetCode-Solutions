class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        r=Counter(ransomNote)
        m=Counter(magazine)
        for i in r:
            if m[i]<r[i]:
                return False
        return True
        
        
       