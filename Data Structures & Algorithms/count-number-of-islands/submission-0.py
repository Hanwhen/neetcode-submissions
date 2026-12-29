class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    self.dfs(grid,i,j)
                    ans+=1
        return ans
        
    def dfs(self,grid: List[List[str]], r: int, c: int) -> None:
        if r < 0 or r > len(grid)-1 or c < 0 or c > len(grid[0])-1 or grid[r][c] != '1':
            return
        grid[r][c] = '2'
        self.dfs(grid,r+1,c) #down
        self.dfs(grid,r-1,c) #up
        self.dfs(grid,r,c+1) #right
        self.dfs(grid,r,c-1) #left
        return
                