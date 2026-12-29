class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for i in nums:
            j = abs(i)-1
            nums[j]=-abs(nums[j])
        return [i+1 for i,x in enumerate(nums) if x>0]