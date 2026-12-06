class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            dict_s = {}
            dict_t = {}
            for s_i, t_i in zip(s,t):
                dict_s[s_i] = dict_s.get(s_i, 0) + 1
                dict_t[t_i] = dict_t.get(t_i, 0) + 1

            print(dict_s, dict_t)
            
            for key in dict_s:
                if key not in dict_t:
                    return False
                
                if dict_s[key] != dict_t[key]:
                    return False

            return True 
            
        return False

        