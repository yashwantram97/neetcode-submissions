class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []

        def isPalindrome(string):
            return string == string[::-1]

        def partitionRecursion(index, partitions):
            if index >= len(s):
                result.append(partitions.copy())
            
            for i in range(index, len(s)):
                if isPalindrome(s[index:i+1]):
                    partitions.append(s[index:i+1])
                    partitionRecursion(i+1, partitions)
                    partitions.pop()
        
        partitionRecursion(0,[])
        return result