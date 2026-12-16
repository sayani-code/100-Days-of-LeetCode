class Solution:
    def isSameAfterReversals(self, num: int) -> bool:

        s= num

        
        rev = 0
        while num > 0:
            d=num%10
            rev = rev * 10 + d
            num //= 10
        rev2=0    
        while rev > 0:
            d=rev%10
            rev2 = rev2 * 10 + d
            rev //= 10
        return rev2==s

        

        
