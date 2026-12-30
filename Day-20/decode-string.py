class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        a = ""
        num = 0

        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)

            elif char == '[':
                stack.append((a, num))
                a = ""
                num = 0

            elif char == ']':
                prev, count = stack.pop()
                a = prev + a * count

            else:
                a += char

        return a
