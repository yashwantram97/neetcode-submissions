class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return ''
        for i, strr in enumerate(strs):
            strs[i] = str(len(strr)) + '#' + strr
        return ''.join(strs)

    def decode(self, s: str) -> List[str]:
        print(s)
        result = []
        if s == "":
            return result
        i = 0
        int_flag = True
        str_as_int = ''
        while i < len(s):
            
            if ord(s[i]) >= 48 and ord(s[i]) <= 57:
                str_as_int += s[i]
                int_flag = True
            
            if int_flag == True and s[i] == '#':
                int_value = int(str_as_int)
                int_flag = False
                result.append(s[i+1:i+int_value+1])
                i = i+int_value+1
                str_as_int = ''
            else:
                i += 1

        return result
