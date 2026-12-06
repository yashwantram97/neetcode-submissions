class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def swapPerm(ls, index):
            if index >= len(nums):
                res.append(ls.copy())
                return

            for i in range(index, len(nums)):
                ls[index], ls[i] = ls[i], ls[index]
                swapPerm(ls, index+1)
                ls[index], ls[i] = ls[i], ls[index]
        
        swapPerm(nums.copy(), 0)
        return res