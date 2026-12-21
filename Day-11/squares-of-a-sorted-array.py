class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        num=[]
        for i in range(len(nums)):
            sq=nums[i]**2
            num.append(sq)
        num.sort()
        return num

        
