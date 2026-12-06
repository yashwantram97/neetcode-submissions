class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        keyboard = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        res = []

        def combination(char, index):
            if index >= len(digits):
                return

            for val in keyboard[digits[index]]:
                combination(char+val, index+1)
                if len(char+val) == len(digits): res.append(char+val)
        
        combination("",0)
        return res