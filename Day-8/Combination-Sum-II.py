
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        candidates.sort()

        def backtrack(start, path, total):
            if total == target:
                res.append(path[:])
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue

                if total + candidates[i] > target:
                    break

                backtrack(i + 1, path + [candidates[i]], total + candidates[i])

        backtrack(0, [], 0)
        return res
