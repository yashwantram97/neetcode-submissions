class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openingChars = set(['(','{','['])
        for char in s:
            if char in openingChars:
                stack.append(char)
            elif (len(stack) > 0) and (char == ')' and stack[-1] == '('):
                stack.pop()
            elif (len(stack) > 0) and (char == '}' and stack[-1] == '{'):
                stack.pop()
            elif (len(stack) > 0) and (char == ']' and stack[-1] == '['):
                stack.pop()
            else:
                stack.append(char)
        return len(stack) == 0

        