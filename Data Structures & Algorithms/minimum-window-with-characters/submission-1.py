import copy

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freqDict = {}
        shortestString = defaultdict(list)
        for char in t:
            freqDict[char] = freqDict.get(char, 0) + 1
        
        for i in range(len(s)):
            if s[i] in freqDict:
                j = i
                tempFreqDict = copy.deepcopy(freqDict)
                while j < len(s):
                    if s[j] in tempFreqDict and tempFreqDict[s[j]] != 0:
                        tempFreqDict[s[j]] = tempFreqDict[s[j]] - 1 
                    if sum(tempFreqDict.values()) == 0:
                        shortestString[j - i] = [i, j]
                        break
                    j += 1
        
        if len(shortestString) == 0:
            return ""
        else:
            start_index, end_index = shortestString[min(shortestString.keys())]
            return s[start_index:end_index+1]
        