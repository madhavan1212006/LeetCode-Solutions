class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if not nums:
            return []
        s=nums[0]
        l=[]
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]+1:
                end=nums[i-1]
                if s==end:
                    l.append(f"{s}")
                else:
                    l.append(f"{s}->{end}")
                s=nums[i]
        end=nums[-1]
        if s==end:
            l.append(f"{s}")
        else:
            l.append(f"{s}->{end}")
        
        return l       




        
        