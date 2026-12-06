class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = []
        for i in range(len(temperatures)):
            isWarmer = False
            count = 1
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    result.append(count)
                    isWarmer = True
                    break
                count += 1
            if not isWarmer:
                result.append(0)
        return result