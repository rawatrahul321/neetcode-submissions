class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_count = 0 
        window_set = set()
        left = 0
        for i in s:
            while i in window_set:
                window_set.remove(s[left])
                left+=1
            window_set.add(i)
            max_count =max(max_count,len(window_set))
        return max_count