class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        s = set(nums)

        for x in nums:
            rev = 0
            while x > 0:
                rev = rev * 10 + x % 10
                x //= 10

            s.add(rev)

        return len(s)
