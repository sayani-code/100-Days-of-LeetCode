class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        w=list(t)
        for ch in s:
            if ch in w:
                w.remove(ch)
            else:
                return 1==0
        if len(w)==0:
            return True
        return 1==0

        
