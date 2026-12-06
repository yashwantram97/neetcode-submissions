class Solution:
    def findIndex(self, target, nums, exclude):
        for key, val in enumerate(nums):
            if val == target and key != exclude:
                return key

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums = sorted(nums)

        l = 0
        r = len(nums) - 1
        while l < r:
            val = sorted_nums[l] + sorted_nums[r]  
            if val - target < 0:
                l += 1
            elif val - target > 0:
                r -= 1
            else:
                break
        
        l_index = self.findIndex(sorted_nums[l], nums , None)
        r_index = self.findIndex(sorted_nums[r], nums, l_index)

        if l_index < r_index:
            return [l_index, r_index]
        else:
            return [r_index, l_index]