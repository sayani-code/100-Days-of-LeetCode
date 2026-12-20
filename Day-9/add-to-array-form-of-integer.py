class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:

        s =0
        for i in num :
            s=s*10+i
        s=s+k
        l=[]
        while(s!=0):
            d = s%10
            l.append(d)
            s=s//10
        l.reverse()

        return l





        
