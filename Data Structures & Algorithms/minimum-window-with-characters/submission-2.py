class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""

        window, count = {}, {}
        wl,wr,minLen = 0,0,float('inf')
        for c in t:
            count[c] = count.get(c, 0) + 1
        have, need = 0, len(count)
        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0) + 1

            if c in count and window[c] == count[c]:
                have += 1

            while have == need:
                if (r - l + 1) < minLen:
                    minLen = r - l + 1
                    wl, wr = l, r
                
                window[s[l]] -= 1
                if s[l] in count and window[s[l]] < count[s[l]]:
                    have -= 1
                l += 1
        
        return s[wl:wr+1] if minLen != float('inf') else ""
