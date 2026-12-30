class Solution:
    def removeStars(self, s: str) -> str:
        a=[]
        for ch in s:
            if ch=="*":
                a.pop()
            else:
                a.append(ch)
        return ''.join(a)            


