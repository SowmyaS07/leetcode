class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        sum=0
        for i in nums:
            if nums.count(i)>1:
                continue
            else:
                sum+=i
        return sum