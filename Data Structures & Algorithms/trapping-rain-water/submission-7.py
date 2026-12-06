class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        maxL = height[l]
        maxR = height[r]
        trappedWater = 0
        while l < r:
            if maxL < maxR:
                l += 1
                lTrappedWater = maxL - height[l]
                if lTrappedWater > 0:
                    trappedWater += lTrappedWater
                if height[l] > maxL:
                    maxL = height[l]
            else:
                r -= 1
                rTrappedWater = maxR - height[r]
                if rTrappedWater > 0:
                    trappedWater += rTrappedWater
                if height[r] > maxR:
                    maxR = height[r]
        return trappedWater