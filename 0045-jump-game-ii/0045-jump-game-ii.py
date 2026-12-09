class Solution:
    def jump(self, nums: list[int]) -> int:
        farthest=0
        jump=0
        c=0
        if len(nums)==1:
            return 0
        l=len(nums)-1
        for i in range(len(nums)):
            farthest=max(farthest,i+nums[i])
            if i==c:
                jump+=1
                c=farthest
                if c>=l:
                    break
        return jump



           