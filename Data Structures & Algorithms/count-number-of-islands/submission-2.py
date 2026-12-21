class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        neighbors = [[0,1], [1,0], [-1, 0], [0,-1]]

        islands = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":

                    islands += 1
                    adj = []
                    adj.append([row, col])
                    grid[row][col] = "0"

                    while adj:
                        s = adj.pop()
                        for pos in neighbors:
                            if self.isValid(grid, s[0] + pos[0], s[1] + pos[1]) and grid[s[0]+pos[0]][s[1]+pos[1]] == "1":
                                adj.append([s[0] + pos[0], s[1] + pos[1]])
                                grid[s[0]+pos[0]][s[1]+pos[1]] = "0"

        return islands
    
    def isValid(self, grid, row, col):

        if row < len(grid) and row > -1 and col < len(grid[0]) and col > -1:
            return True
        return False

        