class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = set()
        result = []
        sub_result = []
        for i in range(len(strs)):
            if i in grouped:
                continue
            sub_result = []
            sub_result.append(strs[i])
            for j in range(i+1, len(strs)):
                if j not in grouped and Counter(strs[i]) == Counter(strs[j]):
                    grouped.add(j)
                    sub_result.append(strs[j])
            result.append(sub_result)
        return result
            
        