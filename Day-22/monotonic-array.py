class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        ascending = all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1))
        descending = all(nums[i] >= nums[i + 1] for i in range(len(nums) - 1))

        return ascending or descending
