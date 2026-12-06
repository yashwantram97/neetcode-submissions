class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        rows = ['.' for _ in range(n)]
        matrix = [rows.copy() for _ in range(n)]
        res = []

        def isValid(r,c,board):
            dupr, dupc = r, c

            r -= 1
            c -= 1
            while (r>=0 and c>=0):
                if board[r][c] == 'Q':
                    return False
                r -= 1
                c -= 1
            
            r, c = dupr, dupc
            c -= 1
            while (c >= 0):
                if board[r][c] == 'Q':
                    return False
                c -= 1

            r, c = dupr, dupc
            r += 1
            c -= 1
            while (r < n and c >= 0):
                if board[r][c] == 'Q':
                    return False
                r += 1
                c -= 1

            return True
            
        
        def NQueens(c, board):
            if c == n:
                ans = ["".join(s) for s in board]
                res.append(ans)
                return
            
            for r in range(0, n):
                if isValid(r,c, board):
                    board[r][c] = 'Q'
                    NQueens(c+1, board)
                    board[r][c] = '.'

        NQueens(0, matrix.copy())      
        return res