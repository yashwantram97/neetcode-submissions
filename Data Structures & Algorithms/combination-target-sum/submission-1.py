class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        def calcCombinationSum(index, target, lst):
            if target == 0:
                res.append(lst.copy())
                if lst: lst.pop()
                return
                
            if index >= len(nums):
                if lst: lst.pop()
                return
            
            if target-nums[index] >= 0:
                lst.append(nums[index])
                calcCombinationSum(index, target-nums[index], lst)
            
            calcCombinationSum(index+1, target, lst)

        calcCombinationSum(0, target, [])
        return res
