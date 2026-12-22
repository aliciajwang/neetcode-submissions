class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = len(heights) 
        cols = len(heights[0])
        pac = set()
        atl = set()

        def dfs(r, c, visited):
            
            visited.add((r,c))
            for x,y in [(r,c+1),(r+1,c),(r-1, c),(r,c-1)]:
                if x < rows and x >= 0 and y < cols and y >= 0 and (x,y) not in visited and heights[x][y] >= heights[r][c]:
                    dfs(x, y, visited)

        for row in range(rows):
            dfs(row, 0, pac)
            dfs(row, cols-1, atl)

        for col in range(cols):
            dfs(0, col, pac)
            dfs(rows-1, col, atl)

        return [[r,c] for r,c in pac & atl]
                 

        