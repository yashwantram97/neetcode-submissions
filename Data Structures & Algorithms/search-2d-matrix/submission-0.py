class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        rowLen = len(matrix)
        colLen = len(matrix[0])
        r = rowLen * colLen - 1

        while l <= r:
            mid = l + (r - l) // 2
            
            i = mid // colLen
            j = mid % colLen

            if matrix[i][j] - target < 0:
                l = mid + 1
            elif matrix[i][j] - target > 0:
                r = mid - 1
            else:
                return True
        
        return False
        