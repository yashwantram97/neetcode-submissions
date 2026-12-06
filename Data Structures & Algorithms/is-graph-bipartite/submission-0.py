from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        visisted_colored = [None for _ in range(len(graph))]

        def bfs(node_index, color):
            q = deque()
            q.append([node_index, color])

            while q:
                current_index, color = q.popleft()
                if visisted_colored[current_index] is None:
                    if color is None or color == 1:
                        visisted_colored[current_index] = 0
                    else:
                        visisted_colored[current_index] = 1

                for node in graph[current_index]:
                    if visisted_colored[node] is None:
                        q.append([node, visisted_colored[current_index]])
                    elif visisted_colored[node] == visisted_colored[current_index]:
                        return False
                        
            return True

        for i in range(len(graph)):
            if visisted_colored[i] is None:
                is_bipartite = bfs(i, None)
                if not is_bipartite:
                    return False
        
        return True
