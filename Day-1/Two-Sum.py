class Solution(object):
    def twoSum(self, nums, target):
        
        self.nums =nums
        self.target= target
        for i  in range(0,len( self.nums)):
            for j  in range(i+1,len( self.nums)):

                self.sum=self.nums[i]+self.nums[j]
                if self.sum ==  self.target:
                    return [i,j]

S= Solution()
