class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        
        s =set()
        d = []
        for i in nums:
            if i in s:
                d.append(i)
            s.add(i)
        return d