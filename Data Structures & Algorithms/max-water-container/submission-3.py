class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxWaterStorage = 0
        while l < r:
            waterStorage = min(heights[l], heights[r]) * (r - l)
            if waterStorage > maxWaterStorage:
                maxWaterStorage = waterStorage
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return maxWaterStorage
