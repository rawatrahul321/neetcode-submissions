class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        sample = {'(':')','{':'}','[':']'}
        for i in s:
            if i in sample:
                stack.append(i)
            elif len(stack)==0 or sample[stack.pop()]!=i:
                return False
        return len(stack)==0