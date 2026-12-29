class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows, cols = len(board), len(board[0])
        visit = set()

        for i in range(rows):
            if board[i][0] == "O":
                board[i][0] = "*"
                visit.add((i, 0))
            
            if board[i][cols - 1] == "O":
                board[i][cols - 1] = "*"
                visit.add((i, cols - 1))
        
        for j in range(cols):
            if board[0][j] == "O":
                board[0][j] = "*"
                visit.add((0, j))
            
            if board[rows - 1][j] == "O":
                board[rows - 1][j] = "*"
                visit.add((rows - 1, j))
        
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while visit:
            i, j = visit.pop()
            

            for dr, dc in directions:
                r, c = i + dr, j + dc
                if r not in range(rows) or c not in range(cols) or board[r][c] != "O":
                    continue
                board[r][c] = "*"
                visit.add((r, c))
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "*":
                    board[i][j] = "O"
                
                elif board[i][j] == "O":
                    board[i][j] = "X"
        