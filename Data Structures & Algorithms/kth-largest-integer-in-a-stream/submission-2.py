import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        heapq.heapify(self.heap)

        for i, val in enumerate(nums):
            if i + 1 > k:
                heapq.heappushpop(self.heap, val)
            else:
                heapq.heappush(self.heap, val)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]