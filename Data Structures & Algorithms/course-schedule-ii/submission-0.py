class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = []

        for node in range(numCourses):
            adj.append([])
        
        for node in prerequisites:
             adj[node[1]].append(node[0])   

        indegree = [0 for _ in range(numCourses)]
        topical_sort_result = []
        q = deque()
        
        for i in range(len(adj)):
            for node in adj[i]:
                indegree[node] += 1
        
        for i,count in enumerate(indegree):
            if count == 0:
                topical_sort_result.append(i)
                q.append(i)
        
        while q:
            index = q.popleft()
        
            for node in adj[index]:
                if indegree[node] > 0:
                    indegree[node] -= 1
                    if indegree[node] == 0:
                        topical_sort_result.append(node)
                        q.append(node)
        
        if len(topical_sort_result) == numCourses:
            return topical_sort_result
        else:
            return []