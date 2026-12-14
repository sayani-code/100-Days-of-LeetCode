
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:

        sign = -1 if (dividend < 0) != (divisor < 0) else 1

        dividend = abs(dividend)
        divisor = abs(divisor)

        ans = 0

        while dividend >= divisor:
            temp = divisor
            multiple = 1

            while dividend >= (temp << 1):
                temp <<= 1
                multiple <<= 1

            dividend -= temp
            ans += multiple

        if sign < 0:
            ans = -ans

        if ans > (1 << 31) - 1:
            return (1 << 31) - 1

        if ans < -(1 << 31):
            return -(1 << 31)

        return ans
