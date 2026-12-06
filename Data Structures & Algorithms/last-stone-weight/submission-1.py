import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-n for n in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            largestStone = -1 * heapq.heappop(maxHeap)
            secondLargestStone = -1 * heapq.heappop(maxHeap)

            if largestStone > secondLargestStone:
                smashedStone = largestStone - secondLargestStone
                heapq.heappush(maxHeap, -1 * smashedStone)
        
        return -1 * maxHeap[0] if maxHeap else 0
