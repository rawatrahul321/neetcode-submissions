class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        cur_min, cur_max = 1, 1

        for num in nums:
            # Save cur_max * num before updating cur_max
            temp = cur_max * num
            cur_max = max(num, temp, cur_min * num)
            cur_min = min(num, temp, cur_min * num)
            res = max(res, cur_max)

        return res