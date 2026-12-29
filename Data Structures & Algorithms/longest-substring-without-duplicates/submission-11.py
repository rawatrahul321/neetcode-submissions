class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = best = 0 
        for i,j in enumerate(s):
            if last.get(j,-1)>=left:
                left = last[j]+1
            last[j]=i
            best = max(best,i-left+1)
        return best