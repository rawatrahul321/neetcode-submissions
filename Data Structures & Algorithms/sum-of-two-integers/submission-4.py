class Solution:
    def getSum(self, a: int, b: int) -> int:
        pos = []
        neg = []
        for i in (a,b):
            if i>0:
                pos.extend([1]*i)
            elif i<0:
                neg.extend([1]*abs(i))
        
        while pos and neg:
            pos.pop()
            neg.pop()
        if neg:
            return int(f"-{len(neg)}")
        return len(pos)