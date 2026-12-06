from queue import Queue

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = Queue()
        minTime = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.put([[i,j],minTime])
        
        while q.qsize() > 0:
            currentNode, minTime = q.get()
            print(currentNode, minTime)
            i,j = currentNode

            top = [i-1,j]
            bottom = [i+1,j]
            left = [i,j-1]
            right = [i,j+1]

            if j == 0:
                left = None
            if j == len(grid[0])-1:
                right = None
            if i == 0:
                top = None
            if i == len(grid)-1:
                bottom = None
            
            print([top, bottom, left, right])
            for node in [top, bottom, left, right]:
                if node != None and grid[node[0]][node[1]] == 1:
                    grid[node[0]][node[1]] = 2
                    q.put([node, minTime+1])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1

        return minTime

                
        