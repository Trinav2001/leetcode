class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows, cols = len(heights), len(heights[0])

        atlantic = set()
        pacific = set()
        output = []

        def dfs(r, c, ocean, prevHeight):
            if r not in range(rows) or c not in range(cols) or heights[r][c] < prevHeight or (r, c) in ocean:
                return
            
            ocean.add((r, c))
            dfs(r + 1, c, ocean, heights[r][c])
            dfs(r - 1, c, ocean, heights[r][c])
            dfs(r, c + 1, ocean, heights[r][c])
            dfs(r, c - 1, ocean, heights[r][c])

            
        
        for j in range(cols):
            dfs(0, j, pacific, heights[0][j])
            dfs(rows - 1, j, atlantic, heights[rows - 1][j])
        
        for i in range(rows):
            dfs(i, 0, pacific, heights[i][0])
            dfs(i, cols - 1, atlantic, heights[i][cols - 1])
        
        for i in range(rows):
            for j in range(cols):
                if (i, j) in atlantic and (i, j) in pacific:
                    output.append([i, j])
        
        return output


        