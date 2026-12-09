class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d=Counter(nums)
        m=max(d.values())
        for k,v in d.items():
            if v==m:
                return k
       