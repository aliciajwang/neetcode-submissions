class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        row = [set() for _ in range(9)] 
        col = [set() for _ in range(9)] 
        square = [set() for _ in range(9)] 

        for r in range(len(board)):
            for c in range(len(board[0])):
                cell = board[r][c]
                if cell == ".":
                    continue
                
                s = (r//3) * 3 + (c//3)
                if cell in row[r] or cell in col[c] or cell in square[s]:
                    return False
                
                row[r].add(cell)
                col[c].add(cell)
                square[s].add(cell)
        
        return True

        