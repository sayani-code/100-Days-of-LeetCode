
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        c_sum = sum(nums[:k])
        max_sum = c_sum

        for i in range(k, len(nums)):
            c_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, c_sum)

        return max_sum / k
# Process II
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        j = 0
        max_sum = float('-inf')

        while j <= len(nums) - k:
            s = 0

            for i in range(j, j + k):
                s += nums[i]

            if s > max_sum:
                max_sum = s

            j += 1

        return max_sum / k
