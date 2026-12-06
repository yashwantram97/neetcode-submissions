class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        
        longest_seq = 0
        for n in nums:
            if n - 1 not in nums_set:
                tmp_longest_seq = 1
                tmp_n = n
                while tmp_n + 1 in nums_set:
                    tmp_longest_seq += 1
                    tmp_n += 1
                if tmp_longest_seq > longest_seq:
                    longest_seq = tmp_longest_seq
        return longest_seq