class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        charDict = {}
        for char in s1:
            charDict[char] = charDict.get(char, 0) + 1

        for i in range(len(s2) - len(s1) + 1):
            if s2[i] in charDict:
                tempCharDict = {}
                j = i
                while j < i + len(s1):
                    print(s2[j])
                    tempCharDict[s2[j]] = tempCharDict.get(s2[j], 0) + 1
                    j += 1
                print(tempCharDict, charDict)
                if tempCharDict == charDict:
                    return True
        return False

        