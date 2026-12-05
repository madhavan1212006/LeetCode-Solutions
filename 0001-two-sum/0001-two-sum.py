class Solution:
    def twoSum(self, arr: List[int], target: int) -> List[int]:
        f={}
    
        for i in range(len(arr)):
            c=target-arr[i]
            if c in f:
                return [f[c],i]
            else:
                f[arr[i]]=i




       