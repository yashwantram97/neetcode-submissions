from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        
        def bfs(root_i, root_j):
            q = deque()
            q.append((root_i, root_j))
            visited.add((root_i, root_j))

            while q:
                i, j = q.popleft()

                # top, bottom, right, left
                nodes = [[i-1,j], [i+1,j], [i,j+1], [i,j-1]]

                if i == 0:
                    nodes[0] = None
                if i == len(grid)-1:
                    nodes[1] = None
                if j == len(grid[0])-1:
                    nodes[2] = None
                if j == 0:
                    nodes[3] = None
                
                for node in nodes:
                    if node is not None and (node[0], node[1]) not in visited and grid[node[0]][node[1]] == "1":
                        visited.add((node[0], node[1]))
                        q.append((node[0], node[1]))

        total_islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and (i,j) not in visited:
                    bfs(i,j)
                    total_islands += 1
        
        return total_islands
