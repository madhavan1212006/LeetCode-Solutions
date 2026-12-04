class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        f={}
        for i in nums:
            f[i]=f.get(i,0)+1
        for i in f.keys():
            if f[i]>1:
                return True
        return False


      
        