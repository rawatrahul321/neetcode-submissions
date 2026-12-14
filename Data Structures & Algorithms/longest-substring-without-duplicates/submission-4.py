class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_count = 0
        window = set()
        left = 0

        for char in s:
            while char in window:
                window.remove(s[left])
                left += 1
            window.add(char)
            max_count = max(max_count, len(window))

        return max_count