class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        l=list(s)
        for i in t:
            if i in l:
                l.remove(i)
            else:
                return i