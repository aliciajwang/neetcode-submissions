class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        offsets = [[1,0],[-1,0],[0,1],[0,-1]]
        islands = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    islands += 1
                    stack = [[r, c]]
                    while stack:
                        cell = stack.pop()
                        grid[cell[0]][cell[1]] = "0"
                        
                        for i in range(len(offsets)):
                            offset = offsets[i]
                            dx, dy = cell[0] + offset[0], cell[1] + offset[1]
                            if self.validCell(dx, dy, grid):
                                stack.append([dx, dy])
        
        return islands

    def validCell(self, dx: int, dy: int, grid: List[List[str]]) -> bool:
        return dx >= 0 and dx < len(grid) and dy >= 0 and dy < len(grid[0]) and grid[dx][dy] != "0"


        