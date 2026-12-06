class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1
                
        sorted_freq = dict(sorted(frequency.items(), key=lambda val: val[1])[-1*k:])
        return list(sorted_freq.keys())
        