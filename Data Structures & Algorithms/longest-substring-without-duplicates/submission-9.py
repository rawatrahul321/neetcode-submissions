class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_count = 0 
        window_set = set()
        for right in range(len(s)):
            while s[right] in window_set:
                window_set.remove(s[left])
                left += 1
            window_set.add(s[right])
            max_count = max(max_count, right - left + 1)
        return max_count