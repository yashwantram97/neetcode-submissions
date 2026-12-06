class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def connectedChars(r, c, visited, index):
            connectedCharsRes = []
            if c > 0 and board[r][c-1] == word[index] and (r,c-1) not in visited:
                connectedCharsRes.append([r,c-1])
            
            if c < len(board[0]) - 1 and board[r][c+1] == word[index] and (r,c+1) not in visited:
                connectedCharsRes.append([r,c+1])
            
            if r > 0 and board[r-1][c] == word[index] and (r-1,c) not in visited:
                connectedCharsRes.append([r-1,c])

            if r < len(board) - 1 and board[r+1][c] == word[index] and (r+1,c) not in visited:
                connectedCharsRes.append([r+1,c])
            
            return connectedCharsRes
        
        def search(r, c, visited, index):
            print(index, visited)
            if index >= len(word):
                return True

            nodes = connectedChars(r, c, visited, index)
            visited.add((r,c))
            for node in nodes:
                ri ,ci = node[0], node[1]
                visited.add((ri,ci))
                if search(ri, ci, visited, index + 1):
                    return True
            visited.remove((r,c))

            return False

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    if search(r,c,set(),1):
                        return True
        
        return False