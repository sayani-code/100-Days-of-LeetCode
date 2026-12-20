class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        s =0
        for i in digits :
            s=s*10+i
        s+=1
        l=[]
        while(s!=0):
            d = s%10
            l.append(d)
            s=s//10
        l.reverse()

        return l





        
