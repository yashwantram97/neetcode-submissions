class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        l, r = 0, 1
        maxSeqLength = 1
        seq = set(s[l:r])
        seqLength = len(seq)
        while r < len(s):
            if s[r] not in seq:
                seq.add(s[r])
                r += 1
                seqLength += 1
            else:
                if l == r-1:
                    r += 1
                l += 1
                seq = set(s[l:r])
                seqLength = len(seq)
            if seqLength > maxSeqLength:
                    maxSeqLength = seqLength
        return maxSeqLength

            
        