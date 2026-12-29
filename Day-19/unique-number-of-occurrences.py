class Solution:
    def uniqueOccurrences(self, arr):
        freq = [arr.count(x) for x in set(arr)]
        return len(freq) == len(set(freq))
