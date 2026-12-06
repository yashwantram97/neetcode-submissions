class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        bucket = defaultdict(list)
        result = []
        for i, num in enumerate(nums):
            frequency[num] = frequency.get(num, 0) + 1
            bucket[i+1] = []
                
        for key, value in frequency.items():
            bucket.get(value).append(key)
        
        i = len(nums)
        while len(result) < k:
            if bucket[i] != []:
                for val in bucket[i]:
                    result.append(val)
            i -= 1
        
        return result


        