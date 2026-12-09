class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        l=[]
        for i in range(len(arr)-1):
                l.append(arr[i+1]-arr[i])
       
        if len(set(l))==1:
            return True
        else:
            return False