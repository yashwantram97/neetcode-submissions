class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates = sorted(candidates)

        def findCombinationSum2(index, total, ls):
            if total == target:
                res.append(ls.copy())
                return
            
            for i in range(index, len(candidates)):
                if i > index and candidates[i] == candidates[i-1]: continue

                if total + candidates[i] > target:
                    break

                ls.append(candidates[i])
                findCombinationSum2(i+1, total + candidates[i], ls)
                ls.pop()

        findCombinationSum2(0, 0, [])
        return res
