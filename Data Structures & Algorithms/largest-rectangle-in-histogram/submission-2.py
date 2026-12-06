class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = -1
        for i in range(len(heights)):
            start = i
            while stack and heights[i] < stack[-1][1]:
                index, height = stack.pop()
                width = i - index
                maxArea = max(width * height, maxArea)
                start = index

            stack.append([start, heights[i]])
            stack.append([i,heights[i]])
        
        for value in stack:
            index, height = value
            width = len(heights) - index
            maxArea = max(width * height, maxArea)
    
        return maxArea
                