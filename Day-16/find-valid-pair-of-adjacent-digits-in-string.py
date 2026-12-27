class Solution:
    def findValidPair(self, s):
        for i in range(len(s) - 1):
            a = s[i]
            b = s[i + 1]

            if a != b and s.count(a) == int(a) and s.count(b) == int(b):
                return a + b

        return ""
