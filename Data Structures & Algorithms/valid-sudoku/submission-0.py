class Solution:

    def isValidRowOrColumn(self, board, is_row=True):
        for i in range(9):
            validation = [0] * 9
            for j in range(9):
                tmp_i = i if is_row else j
                tmp_j = j if is_row else i
                if board[tmp_i][tmp_j] != ".":
                    index = int(board[tmp_i][tmp_j])
                    if validation[index-1] + 1 > 1:
                        return False
                    else:
                        validation[index-1] += 1
        return True

    def isValidGrid(self, board):
        grid_validation = defaultdict(list)
        for i in range(3):
            for j in range(3):
                grid_validation[tuple([i,j])] = [0] * 9
        
        for i in range(9):
            for j in range(9):
                grid_index_i = int(i/3)
                grid_index_j = int(j/3)
                validation = grid_validation[tuple([grid_index_i,grid_index_j])]
                if board[i][j] != ".":
                    index = int(board[i][j])
                    if validation[index-1] + 1 > 1:
                        return False
                    else:
                        validation[index-1] += 1
                        grid_validation[tuple([grid_index_i,grid_index_j])] = validation
        return True



    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not self.isValidRowOrColumn(board, True) or not self.isValidRowOrColumn(board, False) or not self.isValidGrid(board):
            return False
        return True