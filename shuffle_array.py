class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l1=nums[0:n]
        l2=nums[n:]
        l=[]
        for i in range(len(nums)//2):
            l.append(l1[i])
            l.append(l2[i])
        return l        