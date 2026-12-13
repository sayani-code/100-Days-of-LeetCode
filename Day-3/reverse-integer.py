class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        s = 0

        while x != 0:
            d = x % 10

            if s > (2**31 - 1 - d) // 10:
                return 0

            s = s * 10 + d
            x //= 10

        return sign * s
