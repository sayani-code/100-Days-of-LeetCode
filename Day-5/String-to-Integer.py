
class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip()
        sign = 1
        i = 0
        num = 0

        if s[:1] in ['+', '-']:
            sign = -1 if s[0] == '-' else 1
            i = 1

        while i < len(s) and s[i].isdigit():
            num = num * 10 + int(s[i])
            i += 1

        return max(-2**31, min(sign * num, 2**31 - 1))
