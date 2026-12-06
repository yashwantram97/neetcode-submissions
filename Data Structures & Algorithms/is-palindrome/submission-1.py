class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        l = 0
        r = len(s) - 1
        while l <= r:
            if not ((ord(s[l]) >= ord('a') and ord(s[l]) <= ord('z')) 
                or (ord(s[l]) >= ord('0') and ord(s[l]) <= ord('9'))): 
                l += 1
                continue

            if not ((ord(s[r]) >= ord('a') and ord(s[r]) <= ord('z')) 
                or (ord(s[r]) >= ord('0') and ord(s[r]) <= ord('9'))): 
                r -= 1
                continue
            
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                return False
        return True
            