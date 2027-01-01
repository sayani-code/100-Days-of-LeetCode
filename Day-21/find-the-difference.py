class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        w=list(s)
        for ch in t:
            if ch in w:
                w.remove(ch)
            else:
                return ch
        
