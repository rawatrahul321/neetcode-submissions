class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count1, count2 = 0, 0
        res1, res2 = None, None
        
        for i in nums:
            if i == res1:
                count1 += 1
            elif i == res2:
                count2 += 1
            elif count1 == 0:
                res1 = i
                count1 = 1
            elif count2 == 0:
                res2 = i
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1
                
        return [x for x in (res1, res2) if x is not None and nums.count(x) > len(nums) // 3]