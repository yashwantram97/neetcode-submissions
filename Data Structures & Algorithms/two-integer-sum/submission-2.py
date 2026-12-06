class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i, num in enumerate(nums):
            if target - num in prevMap:
                return [prevMap[target - num], i] if prevMap[target - num] < i else [i, prevMap[target - num]]
            prevMap[num] = i