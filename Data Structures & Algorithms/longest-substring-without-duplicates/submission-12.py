class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count = 0 
        maxCount = 0
        d = []
        for i in s:
            while i in d:
                d.pop(0)
                count-=1
            d.append(i)
            count+=1
            maxCount =max(maxCount,count)
        return maxCount