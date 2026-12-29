class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitudes=[]
        a=0
        altitudes.append(a)

        for i in gain:
            a=i+a
            altitudes.append(a)
        altitudes.sort()

        return altitudes[-1]
