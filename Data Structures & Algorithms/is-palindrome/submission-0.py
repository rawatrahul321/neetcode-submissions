class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        d = re.sub('[^a-zA-Z0-9]','',s).lower()
        return d==d[::-1]