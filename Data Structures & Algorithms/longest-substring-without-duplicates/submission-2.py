class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        l, r = 0, 1
        maxSeqLength = 1
        seq = set(s[l:r])
        while r < len(s):
            if s[r] not in seq:
                seq.add(s[r])
                r += 1
            else:
                if l == r-1:
                    r += 1
                l += 1
                seq = set(s[l:r])
            if len(seq) > maxSeqLength:
                    maxSeqLength = len(seq)
        return maxSeqLength

            
        