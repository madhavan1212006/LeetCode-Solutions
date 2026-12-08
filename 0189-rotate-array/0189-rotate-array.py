class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k=k%len(nums)
        l=0
        right=len(nums)-1
        while l<right:
            nums[l],nums[right]=nums[right],nums[l]
            l+=1
            right-=1
        l=0
        right=k-1
        while l<right:
            nums[l],nums[right]=nums[right],nums[l]
            l+=1
            right-=1
        l=k
        right=len(nums)-1
        while l<right:
            nums[l],nums[right]=nums[right],nums[l]
            l+=1
            right-=1
        
        

        





       