class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q = deque()
        fresh = 0

        rows, cols = len(grid), len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh += 1
                
                elif grid[i][j] == 2:
                    q.append((i, j))
        
        if fresh == 0:
            return 0
        
        time = -1
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while q:
            size = len(q)

            while size:
                i, j = q.popleft()

                for dr, dc in directions:
                    r, c = dr + i, dc + j
                    
                    if r not in range(rows) or c not in range(cols) or grid[r][c] != 1:
                        continue

                    grid[r][c] = 2
                    fresh -= 1
                    q.append((r, c))
                
                size -= 1
            
            time += 1
        
        return time if fresh == 0 else -1 


            