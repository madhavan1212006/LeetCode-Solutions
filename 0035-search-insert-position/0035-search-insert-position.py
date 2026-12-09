class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if target not in nums:
            nums.append(target)
            nums.sort()        
        for i in range(len(nums)):
            if target==nums[i]: 
                return i
        
            
        

            


        