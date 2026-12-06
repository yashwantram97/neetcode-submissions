import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        res = []


        for i, point in enumerate(points):
            distance = self.findDistanceToOrigin(point)
            heapq.heappush(minHeap,(distance, i))
        
        for _ in range(k):
            _, index = heapq.heappop(minHeap)
            res.append(points[index])

        return res


    def findDistanceToOrigin(self, point: List[int]) -> float:
        x1, y1, x2, y2 = 0,0,point[0],point[1]
        return math.sqrt(((x1 - x2) ** 2) + ((y1 - y2) ** 2))