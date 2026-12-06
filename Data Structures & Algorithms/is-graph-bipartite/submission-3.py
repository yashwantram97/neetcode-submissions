class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        visited = [None for _ in range(len(graph))]

        def dfs(node, parent_node, prevColor):
            if visited[node] is None:
                if prevColor is None or prevColor == 1:
                    visited[node] = 0
                else:
                    visited[node] = 1
            
            for child_node in graph[node]:
                if visited[child_node] is None and child_node != parent_node:
                    if not dfs(child_node, node, visited[node]):
                        return False
                elif visited[node] == visited[child_node]:
                    return False
            return True
        
        for i in range(len(graph)):
            if visited[i] is None:
                if dfs(i, -1, None) == False:
                    return False
        
        return True