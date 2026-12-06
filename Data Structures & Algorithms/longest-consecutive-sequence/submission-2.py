class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_dict = defaultdict(set)
        
        for key in nums:
            nums_dict[key] = set([key])

        for key, value in nums_dict.items():
            if key - 1 in nums_dict:
                nums_dict[key] = nums_dict[key] | nums_dict[key-1] | set([key])
            if key + 1 in nums_dict:
                nums_dict[key] = nums_dict[key] | nums_dict[key+1] | set([key])
                        
        largest_seq = {}
        for key, value in nums_dict.items():
            if min(nums_dict[key]) in nums_dict:
                nums_dict[key] = nums_dict[key] | nums_dict[min(nums_dict[key])]
            if max(nums_dict[key]) in nums_dict:
                nums_dict[key] = nums_dict[key] | nums_dict[max(nums_dict[key])]
        
            if len(nums_dict[key]) > len(largest_seq):
                largest_seq = nums_dict[key]

        return len(largest_seq)