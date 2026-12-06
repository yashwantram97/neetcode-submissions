class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        largestArea = -1
        for i in range(len(heights)):
            j = i
            while j >= 0:
                commandWidth = min(heights[j:i+1])
                commanLength = (i + 1) - j
                area = commandWidth * commanLength
                if area > largestArea:
                    largestArea = area
                j -= 1
        return largestArea

                
        