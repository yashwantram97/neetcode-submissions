class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        def generateParenthesisRecursion(o,c,paranthesis):
            if o == n and c == n:
                res.append("".join(paranthesis.copy()))
                return
            
            if o < n:
                paranthesis.append('(')
                generateParenthesisRecursion(o+1,c,paranthesis)
                paranthesis.pop()

            if c < o:
                paranthesis.append(')')
                generateParenthesisRecursion(o,c+1,paranthesis)
                paranthesis.pop()

        generateParenthesisRecursion(0,0,[])
        return res