class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        prev = 0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[i],nums[prev]=nums[prev],nums[i]
                prev+=1
        return nums
        