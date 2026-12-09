class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=""
        for i in s:
            if (('a' <= i <= 'z') or ('A' <= i <= 'Z') or ('0' <= i <= '9')):
                st+=i.lower()
        l=0
        r=len(st)-1
        while l<r:
            if st[l]!= st[r]:
                return False
            l+=1
            r-=1
        return True
        
        



        

        