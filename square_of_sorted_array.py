class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=[]
        for i in nums:
            l.append(i*i)
        l.sort()
        return l